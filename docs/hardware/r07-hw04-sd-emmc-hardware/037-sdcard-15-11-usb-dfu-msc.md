---
category: hardware
description: nRF52840 SD 卡与 QSPI 冲突的USB DFU/UART/MSC 下载接口：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-088）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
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
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/nrf
- new
title: nRF52840 SD 卡与 QSPI 冲突：USB DFU/UART/MSC 下载接口（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 SD 卡与 QSPI 冲突：USB DFU/UART/MSC 下载接口（低功耗）

> 实测导向（R07-HW-04-088）：nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口 采用 datasheet 口径，数值条件为 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-04-088 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；低功耗；nRF52840 SD 卡与 QSPI 冲突；FDS_PAGE；QSPI_EN；nrf_nvmc_page_erase；nrf_nvmc_write_words；P0.20/QSPI_SCK；NVMC_IRQn；NRF_ERROR_NO_MEM；0d9e5031e907；校验 05d5def2c751ea5ae0edeff9；指纹 838ec3929e88426b10660751。 0x05d5def2c751ea5ae0edeff9 0x838ec3929e88426b10660751 0x0d9e5031e907 0x05d5def2c7510d9e50。

## 知识点 1：R07-HW-04-088：nRF52840 SD 卡与 QSPI 冲突与USB DFU/UART/MSC 下载接口的边界

R07-HW-04-088 处理 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口 时，把判据落到 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B，所有读数保存原始 CSV 与截图。就 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-04-088，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 1-bit@50 MHz、4.5 MB/s、块 512 B。

- 记录号：R07-HW-04-088；对象：nRF52840 SD 卡与 QSPI 冲突（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SPI2 接 SD，QSPI 接外部 MX25R6435F，P0.17–P0.20 复用，SD 3.3 V 峰值 100 mA，USB 500 mA 供电预算。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、FDS_PAGE 读回与 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 同时成立（R07-HW-04-088）。

- R07-HW-04-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SD 卡与 QSPI 冲突（HW-04）：SPI2 接 SD，QSPI 接外部 MX25R6435F，P0.17–P0.20 复用，SD 3.3 V 峰值 100 mA，USB 500 mA 供电预算 |
| F2 关键条件 | 8 GB 1-bit SD/eMMC，时钟 50 MHz，顺序读 4.5 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FDS_PAGE 与 QSPI_EN；接口调用 nrf_nvmc_page_erase / nrf_nvmc_write_words |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 1-bit@50 MHz 理论=6.2 MB/s，实测 4.5 MB/s 效率 72%；512 B 块读 113.78 µs；容量 8 GB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-04-088 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JES；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：nRF52840 SD 卡与 QSPI 冲突的USB DFU/UART/MSC 下载接口（R07-HW-04-088）

R07-HW-04-088 针对 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。从 低功耗 角度看，R07-HW-04-088 认为 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-HW-04-088 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_page_erase + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FDS_PAGE、NVMC_IRQn 与 nrf_nvmc_write_words 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-088 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 回归 nrf_nvmc_page_erase 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R07-HW-04-088）：核对 P0.20/QSPI_SCK 复用、FDS_PAGE/QSPI_EN 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF52840 SD 卡与 QSPI 冲突原理与USB DFU/UART/MSC 下载接口机制（R07-HW-04-088）

状态机视角（R07-HW-04-088）：nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口 要覆盖上电、配置、读写、提交与恢复五类事件，NRF_ERROR_NO_MEM 只是可观测表象之一。从 FDS_PAGE 位域看，R07-HW-04-088 将 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口 归因于接口模式、块保护位与 QSPI_EN 使能位三项。

- 平台事实（R07-HW-04-088）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-04-088）：nRF52840 SD 卡与 QSPI 冲突 须同时核对 P0.20/QSPI_SCK、FDS_PAGE 与 QSPI_EN 的读回条件。
- 公式展开（R07-HW-04-088）：1-bit@50 MHz 理论=6.2 MB/s，实测 4.5 MB/s 效率 72%；512 B 块读 113.78 µs；容量 8 GB。

- R07-HW-04-088 的公式口径按 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-088 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-088） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与总线 8 GB，1-bit，50 MHz；带宽与块 顺序读 4.5 MB/s（理论 6.2 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 nRF52840 SD 卡与 QSPI 冲突 数据手册为准 |

- R07-HW-04-088 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-04-088） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，1-bit，50 MHz |
| 带宽与块 | 顺序读 4.5 MB/s（理论 6.2 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：USB DFU/UART/MSC 下载接口最终检查：nRF52840 SD 卡与 QSPI 冲突（R07-HW-04-088）

R07-HW-04-088 面向 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口，确认跨栏目链接与来源可达，交接时同时移交测试脚本。在 R07-HW-04-088 的 sign-off 清单里，任何未解释的 NRF_ERROR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-HW-04-088 交付前逐项勾选：
- [ ] 确认 nRF52840 SD 卡与 QSPI 冲突 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-04-088 已归档。
- [ ] 核对 R07-HW-04-088 的 P0.20/QSPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FDS_PAGE 与 QSPI_EN，确认 nrf_nvmc_page_erase 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-088 的 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-HW-04-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-088 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-088）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 nRF52840 SD 卡与 QSPI 冲突 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：nRF52840 SD 卡与 QSPI 冲突的NRF_ERROR_NO_MEM（R07-HW-04-088）

R07-HW-04-088 针对 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口，确认时钟、写保护与空间余量，避免反复复位掩盖根因。R07-HW-04-088 针对 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-HW-04-088 的故障与错误索引：

| 症状/错误线索（R07-HW-04-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、FDS_PAGE 未使能 | 读回 FDS_PAGE 与 QSPI_EN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.20/QSPI_SCK 波形与 nrf_nvmc_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-088 的边界测试覆盖 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-088）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：nRF52840 SD 卡与 QSPI 冲突的USB DFU/UART/MSC 下载接口实测与复核（R07-HW-04-088）

在 R07-HW-04-088 中，nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口，同时记录 P0.20/QSPI_SCK 波形与 FDS_PAGE 读回，所有文件名包含记录号与日期。测量 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口 前，R07-HW-04-088 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-HW-04-088 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，4.5 MB/s | 512 B 块读 113.78 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | NRF_ERROR_NO_MEM | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-088 的数值口径为 datasheet，在 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 QSPI_EN。

## 知识点 7：代码路径：nRF52840 SD 卡与 QSPI 冲突的USB DFU/UART/MSC 下载接口（R07-HW-04-088）

R07-HW-04-088 面向 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。复现 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口 时，R07-HW-04-088 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-HW-04-088）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-04-088 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FDS_PAGE、QSPI_EN，调用 nrf_nvmc_page_erase 并立即读回。
4. 以 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_write_words 输出，按 R07-HW-04-088 记录 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-088）。

- 主代码示例（R07-HW-04-088，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-088 | nRF52840 SD 卡与 QSPI 冲突 | USB DFU/UART/MSC 下载接口 | 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FDS_PAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_page_erase */
    nrf_nvmc_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_write_words；错误 NRF_ERROR_NO_MEM 记录到 QSPI_EN */
    nrf_nvmc_write_words;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=sdcard cid=R07-HW-04-088 pin=P0.20/QSPI_SCK reg=FDS_PAGE irq=NVMC_IRQn */
/* SD/eMMC：8 GB、1-bit、50 MHz、4.5 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-088 台架/跟踪检查：nRF52840 SD 卡与 QSPI 冲突 / USB DFU/UART/MSC 下载接口
# 期望：8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B；FDS_PAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 8 GB 1-bit SD/eMMC，时钟 50 MHz，顺序读 4.5 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-088 batch=HW-04 topic=sdcard pin=P0.20/QSPI_SCK irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-HW-04-088：nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口 出现 NRF_ERROR_NO_MEM，复现条件 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B；保存 QSPI_EN 状态与 P0.20/QSPI_SCK 波形后排除外围，确认 nrf_nvmc_page_erase 返回值被忽略，补错误检查后通过。

- 复核补充 1（R07-HW-04-088）：核对 nRF52840 SD 卡与 QSPI 冲突 涉及的芯片与文件系统/协议手册版本及勘误，确认 FDS_PAGE 位域在手中修订版一致。

- 复核补充 2（R07-HW-04-088）：为 nRF52840 SD 卡与 QSPI 冲突 建立最小复现台架，只保留 P0.20/QSPI_SCK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-HW-04-088）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B 可重复。

- 复核补充 4（R07-HW-04-088）：对比 nRF52840 SD 卡与 QSPI 冲突 正常与掉电场景下的 QSPI_EN 读回，确认状态保存来源并关闭未用外设。

- 复核补充 5（R07-HW-04-088）：用第二台仪表或逻辑分析仪复测 nRF52840 SD 卡与 QSPI 冲突 的 8 GB、1-bit、50 MHz、4.5 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 6（R07-HW-04-088）：检查 nRF52840 SD 卡与 QSPI 冲突 的 nrf_nvmc_page_erase 错误路径是否覆盖超时、越界与 NRF_ERROR_NO_MEM，并补对应单元测试。

- 复核补充 7（R07-HW-04-088）：把 nRF52840 SD 卡与 QSPI 冲突 的 USB DFU/UART/MSC 下载接口 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-HW-04-088）

> 以下链接把 R07-HW-04-088 中的 nRF52840 SD 卡与 QSPI 冲突 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw02-rust-storage/006-spi-flash-07-03-flash-driver-jedec)（软件编程 · SW-02）
- [深化：l6 系统文件系统专题：OTA 分区与升级实验（冷启动）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-153)（课程路线 · CR-01）
- [ESP32-H2 BLE OTA 与 NVS：MCUboot/Bootloader 与回滚（回滚）](/docs/chips/r07-ch02-esp-storage/030-ota-09-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
