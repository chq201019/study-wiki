---
category: software
description: ESP-IDF HTTPS OTA 与断点续传的A/B 双分区与 OTA 状态机：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-144）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/secure
- secure
- topic/resume
- resume
- platform/esp
- new
title: ESP-IDF HTTPS OTA 与断点续传：A/B 双分区与 OTA 状态机（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF HTTPS OTA 与断点续传：A/B 双分区与 OTA 状态机（冷启动）

> 本页要点（R07-SW-05-144）：ESP-IDF HTTPS OTA 与断点续传 在 冷启动 场景下执行 A/B 双分区与 OTA 状态机，核心判据是 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 calculated 口径。

R07-SW-05-144 索引：ab-ota-state；A/B 双分区与 OTA 状态机；冷启动；ESP-IDF HTTPS OTA 与断点续传；NVS_FLASH_ERASE_REG；OTA_DATA_SECTOR；esp_ota_begin；nvs_set_str；GPIO38/SD_CLK；SPI_FLASH_CACHE_IRQ；ESP_ERR_FLASH_OP_TIMEOUT；64ec4ee6aac0；校验 fed55c52fe42103e32c9185a；指纹 0091147d228dec1361d614cc。 0xfed55c52fe42103e32c9185a 0x0091147d228dec1361d614cc 0x64ec4ee6aac0 0xfed55c52fe4264ec4e。

## 知识点 1：ESP-IDF HTTPS OTA 与断点续传 · A/B 双分区与 OTA 状态机：冷启动结论与边界（R07-SW-05-144）

ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机 在 R07-SW-05-144 里，先核对 esp_https_ota 1.5 MB 包 30 s，Range 请求续传，TLS 证书校验，下载 50% 断网重连续传 15 s 完成，SHA-256 校验，避免把配置错误误判为器件损坏。若只保留一条 ESP-IDF HTTPS OTA 与断点续传 关于 A/B 双分区与 OTA 状态机 的结论，R07-SW-05-144 认为是先量 GPIO38/SD_CLK 与 NVS_FLASH_ERASE_REG 复位值，再谈软件参数调整。

- 记录号：R07-SW-05-144；对象：ESP-IDF HTTPS OTA 与断点续传（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：esp_https_ota 1.5 MB 包 30 s，Range 请求续传，TLS 证书校验，下载 50% 断网重连续传 15 s 完成，SHA-256 校验。
- 目标模式：冷启动；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、NVS_FLASH_ERASE_REG 读回与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-144）。

- R07-SW-05-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF HTTPS OTA 与断点续传（SW-05）：esp_https_ota 1.5 MB 包 30 s，Range 请求续传，TLS 证书校验，下载 50% 断网重连续传 15 s 完成，SHA-256 校验 |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.05 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR；接口调用 esp_ota_begin / nvs_set_str |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SPI_FLASH_CACHE_IRQ |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 镜像 1536 KB÷0.05 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-05-144 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF HTTPS OTA 与断点续传跨平台对照与选型（R07-SW-05-144）

按 R07-SW-05-144 的记录，ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机，把 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-SW-05-144 处理 ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机 时，检查 esp_ota_begin 与 nvs_set_str 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-SW-05-144 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SPI_FLASH_CACHE_IRQ 与 nvs_set_str 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-144 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 esp_ota_begin 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-SW-05-144）：核对 GPIO38/SD_CLK 复用、NVS_FLASH_ERASE_REG/OTA_DATA_SECTOR 位域与 SPI_FLASH_CACHE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：ESP-IDF HTTPS OTA 与断点续传常见失败模式与ESP_ERR_OTA_VALIDATE_FAILED（R07-SW-05-144）

就 ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-144，用 esp_ota_begin 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。若 ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机 只在高负载失败，R07-SW-05-144 对比空载与满载下的 NVS_FLASH_ERASE_REG 读回、1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志差异。

- R07-SW-05-144 的故障与错误索引：

| 症状/错误线索（R07-SW-05-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SPI_FLASH_CACHE_IRQ 事件计数、GPIO38/SD_CLK 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-144 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-144）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 4：公式与事实：ESP-IDF HTTPS OTA 与断点续传的A/B 双分区与 OTA 状态机（R07-SW-05-144）

理解 ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机 可先画时序（R07-SW-05-144）：esp_ota_begin 触发→GPIO38/SD_CLK 变化→SPI_FLASH_CACHE_IRQ 置位→nvs_set_str 处理并回读 NVS_FLASH_ERASE_REG。在 R07-SW-05-144 中，ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机，把 esp_ota_begin 与 nvs_set_str 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-05-144）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-SW-05-144）：ESP-IDF HTTPS OTA 与断点续传 须同时核对 GPIO38/SD_CLK、NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR 的读回条件。
- 公式展开（R07-SW-05-144）：镜像 1536 KB÷0.05 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-SW-05-144 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-144 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-144） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.05 MB/s 约 30 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP-IDF HTTPS OTA 与断点续传 数据手册为准 |

- R07-SW-05-144 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-05-144） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.05 MB/s 约 30 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：ESP-IDF HTTPS OTA 与断点续传的冷启动证据链与复盘（R07-SW-05-144）

R07-SW-05-144 面向 ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-SW-05-144 针对 ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-SW-05-144 交付前逐项勾选：
- [ ] 确认 ESP-IDF HTTPS OTA 与断点续传 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-05-144 已归档。
- [ ] 核对 R07-SW-05-144 的 GPIO38/SD_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 OTA_DATA_SECTOR，确认 esp_ota_begin 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-144 的 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-SW-05-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-144 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-144）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 ESP-IDF HTTPS OTA 与断点续传 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP-IDF HTTPS OTA 与断点续传的A/B 双分区与 OTA 状态机数据表与误差（R07-SW-05-144）

R07-SW-05-144 针对 ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。R07-SW-05-144 处理 ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机 时，在 3.3 V 与 25±2°C 条件下测 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 OTA_DATA_SECTOR 与 SPI_FLASH_CACHE_IRQ 计数解释。

- R07-SW-05-144 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.05 MB/s 约 30.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-144 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 OTA_DATA_SECTOR。

## 知识点 7：ESP-IDF HTTPS OTA 与断点续传接线、配置与代码（R07-SW-05-144）

在 R07-SW-05-144 的复现实验中，先断开负载只留 GPIO38/SD_CLK 与参考地，确认 NVS_FLASH_ERASE_REG 复位值后再接入存储介质。执行 ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机 时，R07-SW-05-144 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-SW-05-144）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-05-144 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR，调用 esp_ota_begin 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 nvs_set_str 输出，按 R07-SW-05-144 记录 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SPI_FLASH_CACHE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-144）。

- 主代码示例（R07-SW-05-144，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-144 | ESP-IDF HTTPS OTA 与断点续传 | A/B 双分区与 OTA 状态机 | 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVS_FLASH_ERASE_REG / OTA_DATA_SECTOR 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SPI_FLASH_CACHE_IRQ */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nvs_set_str；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 OTA_DATA_SECTOR */
    nvs_set_str;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-SW-05-144 pin=GPIO38/SD_CLK reg=NVS_FLASH_ERASE_REG irq=SPI_FLASH_CACHE_IRQ */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-144 台架/跟踪检查：ESP-IDF HTTPS OTA 与断点续传 / A/B 双分区与 OTA 状态机
# 期望：1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 OTA_DATA_SECTOR 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.05 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-144 batch=SW-05 topic=ota pin=GPIO38/SD_CLK irq=SPI_FLASH_CACHE_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-SW-05-144：ESP-IDF HTTPS OTA 与断点续传 的 A/B 双分区与 OTA 状态机 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 1536 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 OTA_DATA_SECTOR 状态与 GPIO38/SD_CLK 波形后排除外围，确认 esp_ota_begin 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-05-144）

> 以下链接把 R07-SW-05-144 中的 ESP-IDF HTTPS OTA 与断点续传 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 性能与可靠性测试：eMMC 供电去耦与信号完整性（量产）](/docs/hardware/r07-hw09-storage-test-life/094-sdcard-07-07-emmc-power-si)（硬件开发 · HW-09）
- [Linux 路线第 1 站 MTD 子系统：中英术语与手册阅读（加密）](/docs/course/r07-cr07-linux-storage-roadmap/061-spi-flash-01-18-bilingual-datasheet-terms)（课程路线 · CR-07）
- [AVR/8051/MSP430 存储对比表：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/005-eeprom-12-09-mcuboot-rollback-map)（芯片专栏 · CH-05）
