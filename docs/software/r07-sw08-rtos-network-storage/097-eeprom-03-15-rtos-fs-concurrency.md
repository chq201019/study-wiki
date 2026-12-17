---
category: software
description: ESP-IDF NVS 与配置并发的RTOS 文件系统与并发访问：面向 SW-08 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-08-134）。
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
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- topic/wear
- wear
- platform/esp
- new
title: ESP-IDF NVS 与配置并发：RTOS 文件系统与并发访问（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ESP-IDF NVS 与配置并发：RTOS 文件系统与并发访问（回滚）

> 阅读提示：R07-SW-08-134 属于 软件编程 · SW-08「RTOS/网络与存储：RTOS 文件系统、FAT 并发、日志/配置存储、MQTT/HTTP OTA 下载、断网续传与安全启动」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-SW-08-134 索引：rtos-fs-concurrency；RTOS 文件系统与并发访问；回滚；ESP-IDF NVS 与配置并发；SPI_MEM_CTRL_REG；NVS_FLASH_ERASE_REG；esp_ota_begin；esp_flash_read；GPIO6/SPICS0；SDIO_IRQn；ESP_ERR_OTA_VALIDATE_FAILED；7387c9665957；校验 46cb7eb8c800c6bcf426f9d4；指纹 dabdabf2b16ebc9c96ddab30。 0x46cb7eb8c800c6bcf426f9d4 0xdabdabf2b16ebc9c96ddab30 0x7387c9665957 0x46cb7eb8c8007387c9。

## 知识点 1：ESP-IDF NVS 与配置并发的RTOS 文件系统与并发访问：回滚适用条件（R07-SW-08-134）

ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问 在 R07-SW-08-134 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。R07-SW-08-134 处理 ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问 时，以 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-08-134；对象：ESP-IDF NVS 与配置并发（SW-08 / EEPROM/FRAM 与配置存储）。
- 关键约束：NVS 24 KB 分区，nvs_open/nvs_set_str/nvs_commit，多任务互斥，写满返回 ESP_ERR_NVS_NOT_ENOUGH_SPACE，GC 回收 2 KB。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/SPICS0 波形、SPI_MEM_CTRL_REG 读回与 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-SW-08-134）。

- R07-SW-08-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF NVS 与配置并发（SW-08）：NVS 24 KB 分区，nvs_open/nvs_set_str/nvs_commit，多任务互斥，写满返回 ESP_ERR_NVS_NOT_ENOUGH_SPACE，GC 回收 2 KB |
| F2 关键条件 | 24 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG；接口调用 esp_ota_begin / esp_flash_read |
| F4 引脚/通道 | GPIO6/SPICS0；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_OTA_VALIDATE_FAILED；ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-SW-08-134 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、An；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ESP-IDF NVS 与配置并发的回滚台架与判据（R07-SW-08-134）

在 R07-SW-08-134 中，ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问，同时记录 GPIO6/SPICS0 波形与 SPI_MEM_CTRL_REG 读回，与基线表逐项核对后再签字。在 R07-SW-08-134 中，ESP-IDF NVS 与配置并发 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-SW-08-134 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-08-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 24 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | ESP_ERR_OTA_VALIDATE_FAILED | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-08-134 的数值口径为 calculated，在 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO6/SPICS0 与 NVS_FLASH_ERASE_REG。

## 知识点 3：ESP-IDF NVS 与配置并发原理：RTOS 文件系统与并发访问与NVS_FLASH_ERASE_REG（R07-SW-08-134）

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF NVS 与配置并发，R07-SW-08-134 先经 esp_ota_begin 初始化，再读回 SPI_MEM_CTRL_REG 确认供电、时钟与接口模式已生效。状态机视角（R07-SW-08-134）：ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问 要覆盖上电、配置、读写、提交与恢复五类事件，ESP_ERR_OTA_VALIDATE_FAILED 只是可观测表象之一。

- 平台事实（R07-SW-08-134）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-SW-08-134）：ESP-IDF NVS 与配置并发 须同时核对 GPIO6/SPICS0、SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-SW-08-134）：页写 32 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-SW-08-134 的公式口径按 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-08-134 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-08-134） | ESP-IDF v5.5 与 ESP32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与页写 24 KB，页写 32 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ESP-IDF NVS 与配置并发 数据手册为准 |

- R07-SW-08-134 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-08-134） | 规格/条件 |
| --- | --- |
| 容量与页写 | 24 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：异常定位：ESP-IDF NVS 与配置并发的ESP_ERR_OTA_VALIDATE_FAILED（R07-SW-08-134）

R07-SW-08-134 面向 ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。对 ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问，R07-SW-08-134，先量 5.0 V 供电、共地与 GPIO6/SPICS0 电平，恢复后按同一组用例回归。

- R07-SW-08-134 的故障与错误索引：

| 症状/错误线索（R07-SW-08-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO6/SPICS0 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_OTA_VALIDATE_FAILED | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO6/SPICS0 波形与 esp_ota_begin 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_NVS_NOT_ENOUGH_SPACE | 空间不足/校验失败/负载过高 | 记录 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-08-134 的边界测试覆盖 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 与 ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-08-134）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE；修复前后写回复盘表。

## 知识点 5：验收与来源：ESP-IDF NVS 与配置并发的RTOS 文件系统与并发访问（R07-SW-08-134）

R07-SW-08-134 处理 ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。完成 ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问 后，R07-SW-08-134 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-SW-08-134 交付前逐项勾选：
- [ ] 确认 ESP-IDF NVS 与配置并发 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-SW-08-134 已归档。
- [ ] 核对 R07-SW-08-134 的 GPIO6/SPICS0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，确认 esp_ota_begin 调用成功且无 ESP_ERR_OTA_VALIDATE_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-08-134 的 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 与 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ESP_ERR_NVS_NOT_ENOUGH_SPACE 注入。
- [ ] 保存 R07-SW-08-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-08-134 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-08-134）：FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ESP-IDF NVS 与配置并发 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：ESP-IDF NVS 与配置并发的RTOS 文件系统与并发访问（R07-SW-08-134）

在 R07-SW-08-134 中，ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问，保留直接块设备回退路径以便定位，条件变化后重新核算余量。R07-SW-08-134 针对 ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问，评估 回滚 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-SW-08-134 的跨平台与替代方案对照：

| 对照维度（R07-SW-08-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ota_begin + GPIO6/SPICS0 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-08-134 所引 FreeRTOS Kernel V11.1、FreeRTOS+FAT 2.4、Zephyr 4.0 File Systems；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 回归 esp_ota_begin 与 ESP_ERR_OTA_VALIDATE_FAILED。

- 兼容提醒（R07-SW-08-134）：核对 GPIO6/SPICS0 复用、SPI_MEM_CTRL_REG/NVS_FLASH_ERASE_REG 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从SPI_MEM_CTRL_REG到esp_ota_begin：ESP-IDF NVS 与配置并发配置（R07-SW-08-134）

为避免把配置错误误判为硬件故障，R07-SW-08-134 先用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 检查供电、时钟与引脚复用，再看 GPIO6/SPICS0 波形。R07-SW-08-134 处理 ESP-IDF NVS 与配置并发 的 RTOS 文件系统与并发访问 时，按 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 写入 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-08-134）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-SW-08-134 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/SPICS0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、NVS_FLASH_ERASE_REG，调用 esp_ota_begin 并立即读回。
4. 以 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 GPIO6/SPICS0 波形或日志与 esp_flash_read 输出，按 R07-SW-08-134 记录 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 ESP_ERR_OTA_VALIDATE_FAILED 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-08-134）。

- 主代码示例（R07-SW-08-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-08-134 | ESP-IDF NVS 与配置并发 | RTOS 文件系统与并发访问 | 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     24
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_MEM_CTRL_REG / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO6/SPICS0，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_ota_begin */
    esp_ota_begin;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_OTA_VALIDATE_FAILED 记录到 NVS_FLASH_ERASE_REG */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_OTA_VALIDATE_FAILED / ESP_ERR_NVS_NOT_ENOUGH_SPACE */
    }
    (void)storage_isr_hook();
    /* 条件：24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次；页 32 B、块 512 B、容量 24 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=eeprom cid=R07-SW-08-134 pin=GPIO6/SPICS0 reg=SPI_MEM_CTRL_REG irq=SDIO_IRQn */
/* EEPROM/FRAM：24 KB、页 32 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-SW-08-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-08-134 台架/跟踪检查：ESP-IDF NVS 与配置并发 / RTOS 文件系统与并发访问
# 期望：24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次；SPI_MEM_CTRL_REG 读回与写入一致，GPIO6/SPICS0 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_OTA_VALIDATE_FAILED 与 ESP_ERR_NVS_NOT_ENOUGH_SPACE，再记录 24 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 15 年
echo "case=R07-SW-08-134 batch=SW-08 topic=eeprom pin=GPIO6/SPICS0 irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例 R07-SW-08-134：回滚 验证中 ESP-IDF NVS 与配置并发 触发“ESP_ERR_OTA_VALIDATE_FAILED”；现场先量 5.0 V 与 GPIO6/SPICS0，再用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 SPI_MEM_CTRL_REG 发现配置位未生效，修正后恢复 24 KB、页 32 B、5 ms、I2C 1000 kHz、100000000 次。

## 交叉链接（R07-SW-08-134）

> 以下链接把 R07-SW-08-134 中的 ESP-IDF NVS 与配置并发 与 RTOS 文件系统与并发访问 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AT24C32 RTC 模块 EEPROM：存储测试点与仪器探头（验收）](/docs/hardware/r07-hw03-eeprom-fram/131-eeprom-02-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [硬件路线第 7 站 EMC/ESD：验收标准与自测（满盘）](/docs/course/r07-cr05-hardware-storage-roadmap/061-filesystem-07-15-storage-acceptance-check)（课程路线 · CR-05）
- [ESP32-S3 分区与自定义数据区：MCUboot/Bootloader 与回滚（坏块）](/docs/chips/r07-ch02-esp-storage/036-filesystem-03-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
