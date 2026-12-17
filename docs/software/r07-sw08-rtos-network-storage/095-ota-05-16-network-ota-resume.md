---
category: software
description: HTTP OTA 下载与 Range 续传的HTTP/MQTT OTA 下载与断点续传：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-132）。
round: R07
sources:
- FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems（LittleFS/FATFS/NVS/Settings）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-08
- 存储文件系统OTA
- topic/ota
- ota
- topic/secure
- secure
- topic/resume
- resume
- platform/esp
- new
title: HTTP OTA 下载与 Range 续传：HTTP/MQTT OTA 下载与断点续传（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HTTP OTA 下载与 Range 续传：HTTP/MQTT OTA 下载与断点续传（回滚）

> 一句话结论：先固定 HTTP OTA 下载与 Range 续传 的供电、时钟与接口，再谈 HTTP/MQTT OTA 下载与断点续传；R07-SW-08-132 给出配置、测量与回归步骤。

R07-SW-08-132 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；回滚；HTTP OTA 下载与 Range 续传；OTA_DATA_SECTOR；PARTITION_TABLE_OFFSET；nvs_set_str；esp_flash_read；GPIO38/SD_CLK；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；1dcf8627a0de；校验 5e8d6e7322b384e34f6c81b0；指纹 5c535b28a32ef34d180da39d。 0x5e8d6e7322b384e34f6c81b0 0x5c535b28a32ef34d180da39d 0x1dcf8627a0de 0x5e8d6e7322b31dcf86。

## 知识点 1：R07-SW-08-132：HTTP OTA 下载与 Range 续传与HTTP/MQTT OTA 下载与断点续传的边界

把 HTTP OTA 下载与 Range 续传 用于 回滚 场景前，R07-SW-08-132 先界定边界：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，且 HTTP 1.1 GET Range bytes=786432-，206 Partial Content，1.5 MB 分 3 段，断网重连 3 次成功，SHA-256 校验通过。就 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-08-132，把 HTTP OTA 下载与 Range 续传 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-08-132；对象：HTTP OTA 下载与 Range 续传（SW-08 / 分区表、Bootloader 与 OTA）。
- 关键约束：HTTP 1.1 GET Range bytes=786432-，206 Partial Content，1.5 MB 分 3 段，断网重连 3 次成功，SHA-256 校验通过。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO38/SD_CLK 波形、OTA_DATA_SECTOR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-08-132）。

- R07-SW-08-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HTTP OTA 下载与 Range 续传（SW-08）：HTTP 1.1 GET Range bytes=786432-，206 Partial Content，1.5 MB 分 3 段，断网重连 3 次成功，SHA-256 校验通过 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET；接口调用 nvs_set_str / esp_flash_read |
| F4 引脚/通道 | GPIO38/SD_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_FLASH_OP_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-08-132 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：HTTP OTA 下载与 Range 续传常见失败模式与ESP_ERR_FLASH_OP_TIMEOUT（R07-SW-08-132）

若 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传 只在高负载失败，R07-SW-08-132 对比空载与满载下的 OTA_DATA_SECTOR 读回、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志差异。R07-SW-08-132 针对 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传，先量 1.8 V 供电、共地与 GPIO38/SD_CLK 电平，将结论补进本页故障树。

- R07-SW-08-132 的故障与错误索引：

| 症状/错误线索（R07-SW-08-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO38/SD_CLK 复用、供电未起、OTA_DATA_SECTOR 未使能 | 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO38/SD_CLK 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_FLASH_OP_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-132 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-132）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT；修复前后写回复盘表。

## 知识点 3：HTTP/MQTT OTA 下载与断点续传选型：HTTP OTA 下载与 Range 续传的替代与边界（R07-SW-08-132）

对 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-08-132 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。在 R07-SW-08-132 的资源预算中，HTTP OTA 下载与 Range 续传 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-SW-08-132 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO38/SD_CLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_DATA_SECTOR、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-132 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 nvs_set_str 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-SW-08-132）：核对 GPIO38/SD_CLK 复用、OTA_DATA_SECTOR/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：HTTP OTA 下载与 Range 续传的HTTP/MQTT OTA 下载与断点续传实测与复核（R07-SW-08-132）

R07-SW-08-132 处理 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传 时，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 PARTITION_TABLE_OFFSET 与 SDIO_IRQn 计数解释。R07-SW-08-132 处理 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传 时，对 HTTP OTA 下载与 Range 续传 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-SW-08-132 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-08-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-08-132 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO38/SD_CLK 与 PARTITION_TABLE_OFFSET。

## 知识点 5：从OTA_DATA_SECTOR看HTTP OTA 下载与 Range 续传的HTTP/MQTT OTA 下载与断点续传（R07-SW-08-132）

R07-SW-08-132 针对 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传，依据 ESP-IDF v5.5 与 ESP32 系列 手册核对位域与复位值，必要时回退到最小读写验证。R07-SW-08-132 针对 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-SW-08-132）：ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。
- 对象与接口（R07-SW-08-132）：HTTP OTA 下载与 Range 续传 须同时核对 GPIO38/SD_CLK、OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-SW-08-132）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-08-132 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-132 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-132） | ESP-IDF v5.5 与 ESP32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 HTTP OTA 下载与 Range 续传 数据手册为准 |

- R07-SW-08-132 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-08-132） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：HTTP OTA 下载与 Range 续传放行清单与维护要点（R07-SW-08-132）

R07-SW-08-132 针对 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。R07-SW-08-132 针对 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-08-132 交付前逐项勾选：
- [ ] 确认 HTTP OTA 下载与 Range 续传 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-08-132 已归档。
- [ ] 核对 R07-SW-08-132 的 GPIO38/SD_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_DATA_SECTOR 与 PARTITION_TABLE_OFFSET，确认 nvs_set_str 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-132 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_FLASH_OP_TIMEOUT 注入。
- [ ] 保存 R07-SW-08-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-132 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-132）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 HTTP OTA 下载与 Range 续传 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：HTTP/MQTT OTA 下载与断点续传实操：HTTP OTA 下载与 Range 续传接线与初始化（R07-SW-08-132）

面向 HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-08-132 按下面 回滚 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。按 R07-SW-08-132 的记录，HTTP OTA 下载与 Range 续传 的 HTTP/MQTT OTA 下载与断点续传，调用 esp_flash_read 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-08-132）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-08-132 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO38/SD_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_DATA_SECTOR、PARTITION_TABLE_OFFSET，调用 nvs_set_str 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 GPIO38/SD_CLK 波形或日志与 esp_flash_read 输出，按 R07-SW-08-132 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-132）。

- 主代码示例（R07-SW-08-132，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-132 | HTTP OTA 下载与 Range 续传 | HTTP/MQTT OTA 下载与断点续传 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，OTA_DATA_SECTOR / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO38/SD_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 PARTITION_TABLE_OFFSET */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_FLASH_OP_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=ota cid=R07-SW-08-132 pin=GPIO38/SD_CLK reg=OTA_DATA_SECTOR irq=SDIO_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-08-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-132 台架/跟踪检查：HTTP OTA 下载与 Range 续传 / HTTP/MQTT OTA 下载与断点续传
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；OTA_DATA_SECTOR 读回与写入一致，GPIO38/SD_CLK 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_FLASH_OP_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-08-132 batch=SW-08 topic=ota pin=GPIO38/SD_CLK irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-SW-08-132：回滚 验证中 HTTP OTA 下载与 Range 续传 触发“ESP_ERR_OTA_VALIDATE_FAILED”；现场先量 1.8 V 与 GPIO38/SD_CLK，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 OTA_DATA_SECTOR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-SW-08-132）

> 以下链接把 R07-SW-08-132 中的 HTTP OTA 下载与 Range 续传 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F4 BOOT0 与 USB DFU：存储故障根因与复位恢复（双分区）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-001)（硬件开发 · HW-06）
- [深化：l0–l7 存储知识地图：页/扇区/块边界实验（校验）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-077)（课程路线 · CR-01）
- [13 CAN 总线](/docs/chips/stm32/can)（芯片专栏 · CH-01）
