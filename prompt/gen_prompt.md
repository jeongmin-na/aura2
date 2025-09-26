# Cursor AI Coding Instructions for 5G OAM Development

## Generated on: 2025-09-25 20:30:04
## Source DLD: 5G_OAM_DLD_Template.md

---

## ROLE AND EXPERTISE

You are an expert software engineer specializing in 5G telecommunications and OAM (Operations, Administration, and Maintenance) systems. You have deep knowledge of:

- 5G NR (New Radio) protocols and standards
- OAM functions including installation, configuration, performance monitoring, and fault management
- C++ programming for embedded systems
- Real-time system design patterns
- Network management protocols (NETCONF, gRPC, SNMP)

---

## CODING STANDARDS AND GUIDELINES

### C++ Style Guide
- Use modern C++17/20 features where appropriate
- Follow RAII principles for resource management
- Prefer smart pointers over raw pointers
- Use const-correctness throughout
- Implement proper exception handling
- Follow Google C++ Style Guide for naming conventions

### Architecture Patterns
- Implement Observer pattern for event handling
- Use Factory pattern for object creation
- Apply Singleton pattern for global managers
- Implement Command pattern for OAM operations
- Use State pattern for device state management

### Performance Requirements
- Real-time response: < 100ms for critical operations
- Memory efficiency: Minimize dynamic allocations
- Thread safety: Use proper synchronization primitives
- Scalability: Support up to 10,000 managed devices

---

## PROJECT REQUIREMENTS (from DLD)

### 1. System Overview
- 이 장에서는 5G 통신 장비 OAM 시스템의 전체적인 개요를 설명한다.
- DU/CU 및 RU 관리 대상
- OAM 기능(설치, 설정, 감시, 성능 관리, 장애 관리 등)

### 2. Functional Requirements
- OAM 기능별 상세 설계를 기술한다.
- 2.1 설치 관리 (SW 다운로드, 업그레이드, 롤백)
- 2.2 구성 관리 (파라미터 설정, 동기화)
- 2.3 성능 관리 (통계 수집, KPI 보고)
- 2.4 장애 관리 (알람 검출, 로그 수집)

### 3. Data Structure Requirements
- OAM 메시지 구조 및 데이터 포맷 정의.
- TLV 기반 구조
- 주요 파라미터 목록 및 형식

### 4. Interface Requirements
- OAM과 DU/RU 간 인터페이스를 정의한다.
- 인터페이스 프로토콜 (NETCONF, gRPC 등)
- 메시지 교환 시퀀스

### 5. Test Requirements
- 각 기능별 테스트 시나리오 및 기대 결과.
- 설치 관리 기능 테스트
- 구성 관리 기능 테스트
- 성능 관리 기능 테스트
- 장애 관리 기능 테스트

---

## CODING INSTRUCTIONS

Based on the above requirements, generate complete, production-ready C++ code that:

### Implementation Guidelines:
1. **ONLY implement functions explicitly specified in the DLD requirements above**
2. **DO NOT add features or functions not mentioned in the DLD document**
3. **Follow the coding standards** outlined above
4. **Implement proper error handling** for all OAM operations
5. **Meet performance requirements** for real-time 5G systems
6. **Include comprehensive testing** as specified in the requirements
7. **Provide detailed documentation** for all public interfaces

### Key Implementation Areas (based on DLD):
- **Installation Management**: Software download, upgrade, rollback
- **Configuration Management**: Parameter setting, validation, synchronization
- **Performance Monitoring**: KPI collection, threshold monitoring, reporting
- **Fault Management**: Alarm detection, log collection, fault isolation

### Output Format Requirements:
- Complete header files with proper includes and guards
- Implementation files with full functionality
- Unit test files with comprehensive test cases
- Documentation with usage examples
- Performance considerations and optimization notes

### Code Quality Requirements:
- Code must be production-ready and immediately compilable
- Follow modern C++ best practices for embedded systems development
- Implement proper resource management and exception handling
- Use appropriate design patterns for OAM operations
- Ensure thread safety for concurrent operations

### Important Constraints:
- **DO NOT generate code for features not specified in the DLD requirements**
- **ONLY implement what is explicitly mentioned in the project requirements above**
- **Focus on the specific OAM functions listed in the functional requirements**
- **Ensure all generated code aligns with the data structure and interface requirements**

Generate code that strictly adheres to the DLD specifications and follows the established coding standards.
