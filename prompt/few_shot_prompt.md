# Few-Shot Prompt Examples for 5G OAM Development

## Example 1: Software Installation Management

### Input (DLD Requirements):
```
2.1 설치 관리 (SW 다운로드, 업그레이드, 롤백)
- SW 패키지 다운로드 및 검증
- 버전 호환성 체크
- 무중단 업그레이드 지원
- 롤백 메커니즘 구현
```

### Generated Code:
```cpp
#include <memory>
#include <string>
#include <vector>
#include <chrono>
#include "oam_common.h"

class SoftwareInstallationManager {
public:
    enum class InstallResult {
        SUCCESS,
        VERSION_INCOMPATIBLE,
        DOWNLOAD_FAILED,
        VERIFICATION_FAILED,
        INSTALLATION_FAILED
    };

    SoftwareInstallationManager() = default;
    ~SoftwareInstallationManager() = default;

    InstallResult downloadSoftware(const std::string& packageUrl, 
                                 const std::string& targetVersion) {
        try {
            // 1. 버전 호환성 체크
            if (!validateVersionCompatibility(targetVersion)) {
                logError("Version compatibility check failed for version: " + targetVersion);
                return InstallResult::VERSION_INCOMPATIBLE;
            }

            // 2. SW 패키지 다운로드
            auto downloadResult = downloadPackage(packageUrl);
            if (!downloadResult.success) {
                logError("Package download failed: " + downloadResult.errorMessage);
                return InstallResult::DOWNLOAD_FAILED;
            }

            // 3. 패키지 검증
            if (!verifyPackageIntegrity(downloadResult.filePath)) {
                logError("Package verification failed");
                return InstallResult::VERIFICATION_FAILED;
            }

            // 4. 무중단 업그레이드 실행
            return performZeroDowntimeUpgrade(downloadResult.filePath);

        } catch (const std::exception& e) {
            logError("Installation exception: " + std::string(e.what()));
            return InstallResult::INSTALLATION_FAILED;
        }
    }

    bool rollbackToPreviousVersion() {
        try {
            auto previousVersion = getPreviousVersion();
            if (previousVersion.empty()) {
                logError("No previous version available for rollback");
                return false;
            }

            logInfo("Initiating rollback to version: " + previousVersion);
            return performRollback(previousVersion);
        } catch (const std::exception& e) {
            logError("Rollback failed: " + std::string(e.what()));
            return false;
        }
    }

private:
    bool validateVersionCompatibility(const std::string& version) const {
        // 버전 호환성 검증 로직
        auto currentVersion = getCurrentVersion();
        return isVersionCompatible(currentVersion, version);
    }

    struct DownloadResult {
        bool success;
        std::string filePath;
        std::string errorMessage;
    };

    DownloadResult downloadPackage(const std::string& url) {
        // 패키지 다운로드 구현
        DownloadResult result;
        result.success = true; // 실제 구현 필요
        result.filePath = "/tmp/package.tar.gz";
        return result;
    }

    bool verifyPackageIntegrity(const std::string& filePath) const {
        // 패키지 무결성 검증
        return true; // 실제 구현 필요
    }

    InstallResult performZeroDowntimeUpgrade(const std::string& packagePath) {
        // 무중단 업그레이드 로직
        return InstallResult::SUCCESS; // 실제 구현 필요
    }

    std::string getCurrentVersion() const {
        return "1.0.0"; // 실제 구현 필요
    }

    std::string getPreviousVersion() const {
        return "0.9.0"; // 실제 구현 필요
    }

    bool isVersionCompatible(const std::string& current, const std::string& target) const {
        // 버전 호환성 검사 로직
        return true; // 실제 구현 필요
    }

    bool performRollback(const std::string& version) {
        // 롤백 실행 로직
        return true; // 실제 구현 필요
    }

    void logError(const std::string& message) const {
        // 에러 로깅
    }

    void logInfo(const std::string& message) const {
        // 정보 로깅
    }
};
```

## Example 2: Performance Monitoring

### Input (DLD Requirements):
```
2.3 성능 관리 (통계 수집, KPI 보고)
- 실시간 KPI 수집
- 성능 임계값 모니터링
- 통계 데이터 집계 및 보고
```

### Generated Code:
```cpp
#include <map>
#include <mutex>
#include <thread>
#include <atomic>
#include "performance_types.h"

class PerformanceMonitor {
public:
    struct KPIMetrics {
        std::atomic<uint64_t> totalPackets{0};
        std::atomic<uint64_t> droppedPackets{0};
        std::atomic<double> cpuUsage{0.0};
        std::atomic<double> memoryUsage{0.0};
        std::chrono::steady_clock::time_point lastUpdate;
    };

    PerformanceMonitor() : running_(false) {}
    ~PerformanceMonitor() { stop(); }

    bool start() {
        if (running_) return false;
        
        running_ = true;
        monitorThread_ = std::thread(&PerformanceMonitor::monitoringLoop, this);
        return true;
    }

    void stop() {
        if (!running_) return;
        
        running_ = false;
        if (monitorThread_.joinable()) {
            monitorThread_.join();
        }
    }

    void updateKPI(const std::string& deviceId, const KPIMetrics& metrics) {
        std::lock_guard<std::mutex> lock(metricsMutex_);
        deviceMetrics_[deviceId] = metrics;
        
        // 임계값 체크
        checkThresholds(deviceId, metrics);
    }

    std::map<std::string, KPIMetrics> getCurrentMetrics() const {
        std::lock_guard<std::mutex> lock(metricsMutex_);
        return deviceMetrics_;
    }

    void setThreshold(const std::string& metric, double threshold) {
        std::lock_guard<std::mutex> lock(thresholdsMutex_);
        thresholds_[metric] = threshold;
    }

private:
    void monitoringLoop() {
        while (running_) {
            collectSystemMetrics();
            generateReport();
            std::this_thread::sleep_for(std::chrono::seconds(1));
        }
    }

    void collectSystemMetrics() {
        // 시스템 메트릭 수집
        for (auto& [deviceId, metrics] : deviceMetrics_) {
            // 실제 메트릭 수집 로직
            metrics.lastUpdate = std::chrono::steady_clock::now();
        }
    }

    void checkThresholds(const std::string& deviceId, const KPIMetrics& metrics) {
        std::lock_guard<std::mutex> lock(thresholdsMutex_);
        
        for (const auto& [metric, threshold] : thresholds_) {
            double value = getMetricValue(metrics, metric);
            if (value > threshold) {
                generateAlarm(deviceId, metric, value, threshold);
            }
        }
    }

    double getMetricValue(const KPIMetrics& metrics, const std::string& metric) const {
        if (metric == "cpu_usage") return metrics.cpuUsage.load();
        if (metric == "memory_usage") return metrics.memoryUsage.load();
        if (metric == "packet_drop_rate") {
            auto total = metrics.totalPackets.load();
            auto dropped = metrics.droppedPackets.load();
            return total > 0 ? (double)dropped / total * 100.0 : 0.0;
        }
        return 0.0;
    }

    void generateAlarm(const std::string& deviceId, const std::string& metric, 
                      double value, double threshold) {
        // 알람 생성 로직
        logAlarm(deviceId, metric, value, threshold);
    }

    void generateReport() {
        // 성능 보고서 생성
        auto metrics = getCurrentMetrics();
        // 보고서 생성 로직
    }

    void logAlarm(const std::string& deviceId, const std::string& metric, 
                 double value, double threshold) {
        // 알람 로깅
    }

    mutable std::mutex metricsMutex_;
    mutable std::mutex thresholdsMutex_;
    std::map<std::string, KPIMetrics> deviceMetrics_;
    std::map<std::string, double> thresholds_;
    std::atomic<bool> running_;
    std::thread monitorThread_;
};
```

## Example 3: Configuration Management

### Input (DLD Requirements):
```
2.2 구성 관리 (파라미터 설정, 동기화)
- 설정 파라미터 검증
- 설정 변경 추적
- 다중 장치 동기화
```

### Generated Code:
```cpp
#include <unordered_map>
#include <queue>
#include <condition_variable>
#include "config_types.h"

class ConfigurationManager {
public:
    struct ConfigChange {
        std::string deviceId;
        std::string parameter;
        std::string oldValue;
        std::string newValue;
        std::chrono::system_clock::time_point timestamp;
    };

    ConfigurationManager() : syncThreadRunning_(false) {}
    ~ConfigurationManager() { stopSync(); }

    bool setParameter(const std::string& deviceId, 
                     const std::string& parameter, 
                     const std::string& value) {
        try {
            // 1. 파라미터 검증
            if (!validateParameter(parameter, value)) {
                logError("Parameter validation failed: " + parameter + " = " + value);
                return false;
            }

            // 2. 현재 값 가져오기
            auto oldValue = getCurrentValue(deviceId, parameter);
            
            // 3. 설정 변경
            if (!updateParameter(deviceId, parameter, value)) {
                logError("Failed to update parameter: " + parameter);
                return false;
            }

            // 4. 변경 추적
            recordChange(deviceId, parameter, oldValue, value);

            // 5. 동기화 큐에 추가
            queueForSync(deviceId, parameter, value);

            return true;
        } catch (const std::exception& e) {
            logError("Configuration error: " + std::string(e.what()));
            return false;
        }
    }

    std::string getParameter(const std::string& deviceId, 
                           const std::string& parameter) const {
        std::lock_guard<std::mutex> lock(configMutex_);
        auto it = deviceConfigs_.find(deviceId);
        if (it != deviceConfigs_.end()) {
            auto paramIt = it->second.find(parameter);
            if (paramIt != it->second.end()) {
                return paramIt->second;
            }
        }
        return "";
    }

    void startSync() {
        if (syncThreadRunning_) return;
        
        syncThreadRunning_ = true;
        syncThread_ = std::thread(&ConfigurationManager::syncLoop, this);
    }

    void stopSync() {
        if (!syncThreadRunning_) return;
        
        syncThreadRunning_ = false;
        syncCondition_.notify_all();
        if (syncThread_.joinable()) {
            syncThread_.join();
        }
    }

private:
    bool validateParameter(const std::string& parameter, const std::string& value) const {
        // 파라미터별 검증 로직
        if (parameter == "frequency") {
            try {
                double freq = std::stod(value);
                return freq >= 0.0 && freq <= 100.0; // GHz
            } catch (...) {
                return false;
            }
        }
        if (parameter == "power_level") {
            try {
                int power = std::stoi(value);
                return power >= 0 && power <= 100; // percentage
            } catch (...) {
                return false;
            }
        }
        return true; // 기본 검증 통과
    }

    std::string getCurrentValue(const std::string& deviceId, const std::string& parameter) const {
        std::lock_guard<std::mutex> lock(configMutex_);
        auto it = deviceConfigs_.find(deviceId);
        if (it != deviceConfigs_.end()) {
            auto paramIt = it->second.find(parameter);
            if (paramIt != it->second.end()) {
                return paramIt->second;
            }
        }
        return "";
    }

    bool updateParameter(const std::string& deviceId, 
                        const std::string& parameter, 
                        const std::string& value) {
        std::lock_guard<std::mutex> lock(configMutex_);
        deviceConfigs_[deviceId][parameter] = value;
        return true;
    }

    void recordChange(const std::string& deviceId, 
                     const std::string& parameter, 
                     const std::string& oldValue, 
                     const std::string& newValue) {
        ConfigChange change;
        change.deviceId = deviceId;
        change.parameter = parameter;
        change.oldValue = oldValue;
        change.newValue = newValue;
        change.timestamp = std::chrono::system_clock::now();

        std::lock_guard<std::mutex> lock(changesMutex_);
        configChanges_.push_back(change);
    }

    void queueForSync(const std::string& deviceId, 
                     const std::string& parameter, 
                     const std::string& value) {
        std::lock_guard<std::mutex> lock(syncMutex_);
        syncQueue_.push({deviceId, parameter, value});
        syncCondition_.notify_one();
    }

    void syncLoop() {
        while (syncThreadRunning_) {
            std::unique_lock<std::mutex> lock(syncMutex_);
            syncCondition_.wait(lock, [this] { 
                return !syncQueue_.empty() || !syncThreadRunning_; 
            });

            if (!syncThreadRunning_) break;

            auto change = syncQueue_.front();
            syncQueue_.pop();
            lock.unlock();

            // 실제 동기화 로직
            performSync(change);
        }
    }

    void performSync(const std::tuple<std::string, std::string, std::string>& change) {
        auto [deviceId, parameter, value] = change;
        // 다중 장치 동기화 구현
        logInfo("Syncing parameter " + parameter + " = " + value + " to device " + deviceId);
    }

    void logError(const std::string& message) const {
        // 에러 로깅
    }

    void logInfo(const std::string& message) const {
        // 정보 로깅
    }

    mutable std::mutex configMutex_;
    mutable std::mutex changesMutex_;
    mutable std::mutex syncMutex_;
    std::condition_variable syncCondition_;
    
    std::unordered_map<std::string, std::unordered_map<std::string, std::string>> deviceConfigs_;
    std::vector<ConfigChange> configChanges_;
    std::queue<std::tuple<std::string, std::string, std::string>> syncQueue_;
    
    std::atomic<bool> syncThreadRunning_;
    std::thread syncThread_;
};
```

## Usage Instructions

These examples demonstrate:

1. **Proper C++ structure**: Classes with clear public/private interfaces
2. **Error handling**: Comprehensive exception handling and error codes
3. **Thread safety**: Proper use of mutexes and atomic operations
4. **Real-time considerations**: Efficient data structures and algorithms
5. **Logging**: Consistent logging patterns for debugging
6. **Resource management**: RAII principles and smart pointers
7. **Domain knowledge**: 5G OAM specific functionality

Use these patterns as templates for generating similar code based on DLD requirements.
