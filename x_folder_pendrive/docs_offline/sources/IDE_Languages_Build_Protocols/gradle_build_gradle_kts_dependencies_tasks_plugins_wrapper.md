# gradle — build.gradle.kts dependencies tasks plugins wrapper

- Category: IDE_Languages_Build_Protocols
- Library ID: /gradle/gradle
- Source: Context7 MCP

### Add dependencies in build.gradle.kts

Source: https://github.com/gradle/gradle/blob/master/platforms/documentation/docs/src/docs/userguide/reference/core-plugins/java_library_plugin.adoc

Kotlin DSL to add dependencies on external libraries in a modular Java project.

```kotlin
dependencies {
    implementation 'com.google.code.gson:gson:2.8.9'
    implementation 'org.apache.commons:commons-lang3:3.10'
    implementation 'commons-cli:commons-cli:1.4'
}
```

--------------------------------

### New way: configure existing wrapper task in build.gradle.kts

Source: https://github.com/gradle/gradle/blob/master/platforms/documentation/docs/src/docs/userguide/releases/upgrading/upgrading_version_4.adoc

Recommended approach in Gradle 4.8: configure the existing wrapper task rather than defining a new one.

```kotlin
tasks.wrapper {
    ...
}
```

--------------------------------

### Upgrading Gradle to Version 4 > [4.8] Configure existing `wrapper` and `init` tasks

Source: https://github.com/gradle/gradle/blob/master/platforms/documentation/docs/src/docs/userguide/releases/upgrading/upgrading_version_4.adoc

[[rel4.8:configure_internal_tasks]]
=== [4.8] Configure existing `wrapper` and `init` tasks

You should no longer define your own `wrapper` and `init` tasks. Configure the existing tasks instead, for example by converting this:

====
[.multi-language-sample]
=====
.build.gradle.kts
[source,kotlin]
----
task<Wrapper>("wrapper") {
    ...
}
----
=====
[.multi-language-sample]
=====
.build.gradle
[source, groovy]
----
task wrapper(type: Wrapper) {
    ...
}
----
=====
====

to this:

====
[.multi-language-sample]
=====
.build.gradle.kts
[source,kotlin]
----
tasks.wrapper {
    ...
}
----
=====
[.multi-language-sample]
=====
.build.gradle
[source, groovy]
----
wrapper {
    ...
}
----
=====
====


--------------------------------

### Kotlin DSL Java library with JUnit 4 tests

Source: https://github.com/gradle/gradle/blob/master/platforms/documentation/docs/src/snippets/reference/dsl-apis/accessors/kotlin/build.gradle.kts

A build.gradle.kts (Kotlin DSL) snippet applying the java-library plugin, declaring junit:junit:4.13.2 on the testImplementation configuration, and configuring the test task with useJUnit() so JUnit 4 tests run. This is a direct example of a Java library project with JUnit 4 tests written in the Kotlin DSL.

```kotlin
plugins {
    `java-library`
}

dependencies {                              // <1>
    api("junit:junit:4.13.2")
    implementation("junit:junit:4.13.2")
    testImplementation("junit:junit:4.13.2")
}

configurations {                            // <1>
    implementation {
        resolutionStrategy.failOnVersionConflict()
    }
}

sourceSets {                                // <2>
    main {                                  // <3>
        java.srcDir("src/core/java")
    }
}

java {                                      // <4>
    sourceCompatibility = JavaVersion.VERSION_11
    targetCompatibility = JavaVersion.VERSION_11
}

tasks {
    test {                                  // <5>
        testLogging.showExceptions = true
        useJUnit()
    }
}
```

--------------------------------

### Apply publishing plugins in build.gradle.kts

Source: https://github.com/gradle/gradle/blob/master/platforms/documentation/docs/src/docs/userguide/reference/plugin-development/preparing_to_publish.adoc

Applies Maven, Ivy, and Plugin Portal publishing plugins in a Kotlin build script. Replace '<latest-version>' with the current Plugin Publish Plugin version. This sets up tasks for generating JARs, POM, and module metadata.

```kotlin
plugins {
    id("maven-publish")                                         // Maven
    id("ivy-publish")                                           // Ivy
    id("com.gradle.plugin-publish") version "<latest-version>"  // Plugin Portal
}
```
