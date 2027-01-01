plugins {
    kotlin("jvm") version "2.1.20"
    `maven-publish`
    signing
}

group = "ws.quran"
version = "1.0.0"

repositories { mavenCentral() }

dependencies {
    // Android ships org.json; on the JVM it is one small dependency.
    implementation("org.json:json:20240303")
    testImplementation(kotlin("test"))
}

kotlin { jvmToolchain(17) }

// Maven Central requires sources and javadoc jars alongside the binary.
java { withSourcesJar(); withJavadocJar() }

publishing {
    publications {
        create<MavenPublication>("maven") {
            from(components["java"])
            artifactId = "quran-text"
            pom {
                name.set("quran-text")
                description.set("Read the quran-text dataset: the Qurʾān in seven riwāyāt with pages, lines, āyāt, waqf marks and one shared word numbering. Ḥafṣ bundled.")
                url.set("https://quran.ws")
                licenses {
                    license {
                        name.set("Creative Commons Attribution 4.0 International")
                        url.set("https://creativecommons.org/licenses/by/4.0/")
                    }
                }
                developers {
                    developer { id.set("quran-ws"); name.set("quran-ws"); email.set("service@quran.ws") }
                }
                scm {
                    url.set("https://github.com/quran-ws/quran-text")
                    connection.set("scm:git:https://github.com/quran-ws/quran-text.git")
                    developerConnection.set("scm:git:ssh://git@github.com/quran-ws/quran-text.git")
                }
            }
        }
    }
    repositories {
        // .github/workflows/publish-packages.yml zips this folder and sends it to Maven Central.
        maven {
            name = "bundle"
            url = uri(layout.buildDirectory.dir("bundle"))
        }
    }
}

// Central rejects unsigned artifacts. The workflow gives the key as the Gradle property
// signingInMemoryKey, from the secrets of the repository. Without it, useGpgCmd() shells out
// to the gpg on PATH and signs with signing.gnupg.keyName in ~/.gradle/gradle.properties.
// Private key material and Central credentials never belong here.
signing {
    setRequired({ gradle.taskGraph.hasTask("publish") })
    val key = findProperty("signingInMemoryKey") as String?
    if (key.isNullOrBlank()) useGpgCmd()
    else useInMemoryPgpKeys(key, findProperty("signingInMemoryKeyPassword") as String? ?: "")
    sign(publishing.publications["maven"])
}

tasks.jar { metaInf { from("LICENSE", "NOTICE.md"); from("LICENSES") { into("LICENSES") } } }

tasks.test { useJUnitPlatform() }
