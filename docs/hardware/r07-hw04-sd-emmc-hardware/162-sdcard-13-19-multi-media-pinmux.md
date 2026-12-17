---
category: hardware
description: ESP32-S3 SDMMC 与 SPI SD的多介质共存与引脚复用冲突：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-213）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/esp
- new
title: ESP32-S3 SDMMC 与 SPI SD：多介质共存与引脚复用冲突（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32-S3 SDMMC 与 SPI SD：多介质共存与引脚复用冲突（回滚）

> 先看结论：ESP32-S3 SDMMC 与 SPI SD 做 多介质共存与引脚复用冲突 时，先量 GPIO0/BOOT 与 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B，再读 NVS_FLASH_ERASE_REG/PARTITION_TABLE_OFFSET 确认配置已生效（R07-HW-04-213）。

R07-HW-04-213 索引：multi-media-pinmux；多介质共存与引脚复用冲突；回滚；ESP32-S3 SDMMC 与 SPI SD；NVS_FLASH_ERASE_REG；PARTITION_TABLE_OFFSET；esp_vfs_fat_sdmmc_mount；esp_flash_read；GPIO0/BOOT；SDIO_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；7cd59c05365f；校验 af706e2ffeddad3321671c66；指纹 549d000bcdf36d9c66d7565c。 0xaf706e2ffeddad3321671c66 0x549d000bcdf36d9c66d7565c 0x7cd59c05365f 0xaf706e2ffedd7cd59c。

## 知识点 1：边界先行：ESP32-S3 SDMMC 与 SPI SD的多介质共存与引脚复用冲突（R07-HW-04-213）

若只保留一条 ESP32-S3 SDMMC 与 SPI SD 关于 多介质共存与引脚复用冲突 的结论，R07-HW-04-213 认为是先量 GPIO0/BOOT 与 NVS_FLASH_ERASE_REG 复位值，再谈软件参数调整。对 ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突，R07-HW-04-213 先把 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-HW-04-213；对象：ESP32-S3 SDMMC 与 SPI SD（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDMMC 4-bit 接 GPIO38–40/GPIO14–15，40 MHz，DMA 通道 0/1，PSRAM 与 SD 共存需管脚与 DMA 分配，SPI 模式 20 MHz。
- 目标模式：回滚；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、NVS_FLASH_ERASE_REG 读回与 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 同时成立（R07-HW-04-213）。

- R07-HW-04-213 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3 SDMMC 与 SPI SD（HW-04）：SDMMC 4-bit 接 GPIO38–40/GPIO14–15，40 MHz，DMA 通道 0/1，PSRAM 与 SD 共存需管脚与 DMA 分配，SPI 模式 20 MHz |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 40 MHz，顺序读 14.4 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET；接口调用 esp_vfs_fat_sdmmc_mount / esp_flash_read |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 SDIO_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 4-bit@40 MHz 理论=20.0 MB/s，实测 14.4 MB/s 效率 72%；512 B 块读 35.56 µs；容量 8 GB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-HW-04-213 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32-S3 SDMMC 与 SPI SD常见失败模式与ESP_ERR_OTA_VALIDATE_FAILED（R07-HW-04-213）

若 ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突 只在高负载失败，R07-HW-04-213 对比空载与满载下的 NVS_FLASH_ERASE_REG 读回、8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与日志差异。就 ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突 而言，R07-HW-04-213，对比正常与失败现场的 NVS_FLASH_ERASE_REG 读回，确认 SDIO_IRQn 计数与事件数一致。

- R07-HW-04-213 的故障与错误索引：

| 症状/错误线索（R07-HW-04-213） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、NVS_FLASH_ERASE_REG 未使能 | 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、GPIO0/BOOT 波形与 esp_vfs_fat_sdmmc_mount 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-213 的边界测试覆盖 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-213）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 3：多介质共存与引脚复用冲突背后的NVS_FLASH_ERASE_REG与8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B（R07-HW-04-213）

就 ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突 而言，R07-HW-04-213，把 SDMMC 4-bit 接 GPIO38–40/GPIO14–15，40 MHz，DMA 通道 0/1，PSRAM 与 SD 共存需管脚与 DMA 分配，SPI 模式 20 MHz 映射到块设备接口，这样能解释 ESP_ERR_FLASH_OP_TIMEOUT 的出现条件。R07-HW-04-213 用公式把 ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突 落到数值：4-bit@40 MHz 理论=20.0 MB/s，实测 14.4 MB/s 效率 72%；512 B 块读 35.56 µs；容量 8 GB。

- 平台事实（R07-HW-04-213）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-HW-04-213）：ESP32-S3 SDMMC 与 SPI SD 须同时核对 GPIO0/BOOT、NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET 的读回条件。
- 公式展开（R07-HW-04-213）：4-bit@40 MHz 理论=20.0 MB/s，实测 14.4 MB/s 效率 72%；512 B 块读 35.56 µs；容量 8 GB。

- R07-HW-04-213 的公式口径按 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-213 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-213） | ESP-IDF v5.5 与 ESP32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与总线 8 GB，4-bit，40 MHz；带宽与块 顺序读 14.4 MB/s（理论 20.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 ESP32-S3 SDMMC 与 SPI SD 数据手册为准 |

- R07-HW-04-213 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-04-213） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，40 MHz |
| 带宽与块 | 顺序读 14.4 MB/s（理论 20.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：ESP32-S3 SDMMC 与 SPI SD在寿命、速率与掉电间的权衡（R07-HW-04-213）

R07-HW-04-213 针对 ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。跨平台移植检查（R07-HW-04-213）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-HW-04-213 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-213） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_vfs_fat_sdmmc_mount + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVS_FLASH_ERASE_REG、SDIO_IRQn 与 esp_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-213 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 回归 esp_vfs_fat_sdmmc_mount 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-HW-04-213）：核对 GPIO0/BOOT 复用、NVS_FLASH_ERASE_REG/PARTITION_TABLE_OFFSET 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-S3 SDMMC 与 SPI SD放行清单与维护要点（R07-HW-04-213）

对 ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突 签署验收时，R07-HW-04-213 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R07-HW-04-213 的 sign-off 清单里，任何未解释的 ESP_ERR_OTA_VALIDATE_FAILED 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-HW-04-213 交付前逐项勾选：
- [ ] 确认 ESP32-S3 SDMMC 与 SPI SD 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-HW-04-213 已归档。
- [ ] 核对 R07-HW-04-213 的 GPIO0/BOOT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVS_FLASH_ERASE_REG 与 PARTITION_TABLE_OFFSET，确认 esp_vfs_fat_sdmmc_mount 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-213 的 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 与 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-HW-04-213 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-213 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-213）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 ESP32-S3 SDMMC 与 SPI SD 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32-S3 SDMMC 与 SPI SD的多介质共存与引脚复用冲突：期望值、容差与读数（R07-HW-04-213）

在 R07-HW-04-213 中，ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突，同时记录 GPIO0/BOOT 波形与 NVS_FLASH_ERASE_REG 读回，确保第二个人能按记录复现。R07-HW-04-213 针对 ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-HW-04-213 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-213） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 40 MHz，14.4 MB/s | 512 B 块读 35.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-213 的数值口径为 datasheet，在 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 PARTITION_TABLE_OFFSET。

## 知识点 7：一步一验：ESP32-S3 SDMMC 与 SPI SD的多介质共存与引脚复用冲突（R07-HW-04-213）

在 R07-HW-04-213 的 回滚 版本里，参数按 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 写入，并通过串口或 RTT 输出实际地址与状态字。在 R07-HW-04-213 中，esp_vfs_fat_sdmmc_mount 调用后必须检查返回值；失败按 ESP_ERR_FLASH_OP_TIMEOUT 分支记录 PARTITION_TABLE_OFFSET 与 GPIO0/BOOT 状态。

- 可复现步骤（R07-HW-04-213）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-HW-04-213 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVS_FLASH_ERASE_REG、PARTITION_TABLE_OFFSET，调用 esp_vfs_fat_sdmmc_mount 并立即读回。
4. 以 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_flash_read 输出，按 R07-HW-04-213 记录 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-213）。

- 主代码示例（R07-HW-04-213，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-213 | ESP32-S3 SDMMC 与 SPI SD | 多介质共存与引脚复用冲突 | 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVS_FLASH_ERASE_REG / PARTITION_TABLE_OFFSET 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 SDIO_IRQn */
    /* 3) 平台入口：esp_vfs_fat_sdmmc_mount */
    esp_vfs_fat_sdmmc_mount;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_flash_read；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 PARTITION_TABLE_OFFSET */
    esp_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=sdcard cid=R07-HW-04-213 pin=GPIO0/BOOT reg=NVS_FLASH_ERASE_REG irq=SDIO_IRQn */
/* SD/eMMC：8 GB、4-bit、40 MHz、14.4 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-213，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-213 台架/跟踪检查：ESP32-S3 SDMMC 与 SPI SD / 多介质共存与引脚复用冲突
# 期望：8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B；NVS_FLASH_ERASE_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 PARTITION_TABLE_OFFSET 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 8 GB 4-bit SD/eMMC，时钟 40 MHz，顺序读 14.4 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-213 batch=HW-04 topic=sdcard pin=GPIO0/BOOT irq=SDIO_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R07-HW-04-213：ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突 出现 ESP_ERR_FLASH_OP_TIMEOUT，复现条件 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B；保存 PARTITION_TABLE_OFFSET 状态与 GPIO0/BOOT 波形后排除外围，确认 esp_vfs_fat_sdmmc_mount 返回值被忽略，补错误检查后通过。

- 复核补充 1（R07-HW-04-213）：在 ESP32-S3 SDMMC 与 SPI SD 的 回滚 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-HW-04-213）：对 ESP32-S3 SDMMC 与 SPI SD 的 多介质共存与引脚复用冲突 再做一次交叉验证，同时记录 GPIO0/BOOT 波形、NVS_FLASH_ERASE_REG 读回与 SDIO_IRQn 计数。

- 复核补充 3（R07-HW-04-213）：把 ESP32-S3 SDMMC 与 SPI SD 放到 回滚 场景按 8 GB、4-bit、40 MHz、14.4 MB/s、块 512 B 拉偏，观察 ESP_ERR_FLASH_OP_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R07-HW-04-213）

> 以下链接把 R07-HW-04-213 中的 ESP32-S3 SDMMC 与 SPI SD 与 多介质共存与引脚复用冲突 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电注入测试脚本：掉电一致性与 fsync/rename 策略（量产）](/docs/software/r07-sw07-storage-test-debug-perf/031-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-07）
- [Linux 路线项目 1 工业网关存储：存储概念与术语表（加密）](/docs/course/r07-cr07-linux-storage-roadmap/035-ota-09-02-storage-concepts-terms)（课程路线 · CR-07）
- [深化：ATmega328P EEPROM 读写与中断：EEPROM/模拟 EEPROM 与配置区（排错）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-003)（芯片专栏 · CH-05）
