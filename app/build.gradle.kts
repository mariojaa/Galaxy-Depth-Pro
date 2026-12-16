plugins { id("com.android.application") version "8.7.3" }
android {
 namespace = "com.mariojaa.galaxydepthpro"
 compileSdk = 35
 defaultConfig { applicationId = "com.mariojaa.galaxydepthpro.rebuilt"; minSdk = 34; targetSdk = 35; versionCode = 22; versionName = "2.2" }
 flavorDimensions += "face"
 productFlavors {
  create("depth") { dimension = "face"; resValue("string", "collection_name", "Galaxy Depth Pro") }
  create("classic") { dimension = "face"; applicationIdSuffix = ".classic"; resValue("string", "collection_name", "Galaxy Classic") }
  create("minimal") { dimension = "face"; applicationIdSuffix = ".minimal"; resValue("string", "collection_name", "Minimal Edge") }
  create("fitness") { dimension = "face"; applicationIdSuffix = ".fitness"; resValue("string", "collection_name", "Fitness Ring") }
  create("elegant") { dimension = "face"; applicationIdSuffix = ".elegant"; resValue("string", "collection_name", "Elegant Analog") }
  create("imf") { dimension = "face"; applicationIdSuffix = ".imf"; resValue("string", "collection_name", "Missão Impossível") }
  create("vendetta") { dimension = "face"; applicationIdSuffix = ".vendetta"; resValue("string", "collection_name", "V de Vingança") }
  create("horizon") { dimension = "face"; applicationIdSuffix = ".horizon"; resValue("string", "collection_name", "Cosmic Horizon") }
  create("avengers") { dimension = "face"; applicationIdSuffix = ".avengers"; resValue("string", "collection_name", "Avengers") }
 }
}

