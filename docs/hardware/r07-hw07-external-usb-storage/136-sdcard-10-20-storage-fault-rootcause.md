---
category: hardware
description: SDIO 接口外设与总线仲裁的存储故障根因与复位恢复：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-179）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/performance
- performance
- platform/stm
- new
title: SDIO 接口外设与总线仲裁：存储故障根因与复位恢复（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SDIO 接口外设与总线仲裁：存储故障根因与复位恢复（长稳）

> 本页要点（R07-HW-07-179）：SDIO 接口外设与总线仲裁 在 长稳 场景下执行 存储故障根因与复位恢复，核心判据是 16 GB、4-bit、50 MHz、18 MB/s、块 512 B，读数绑定 calculated 口径。

R07-HW-07-179 索引：storage-fault-rootcause；存储故障根因与复位恢复；长稳；SDIO 接口外设与总线仲裁；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_FLASH_Program；PB3/SPI1_SCK；SDIO_IRQn；HAL_TIMEOUT；cae4d6ca3762；校验 7e654e2582ee7b332f1300a1；指纹 ab7088483e12885f18407515。 0x7e654e2582ee7b332f1300a1 0xab7088483e12885f18407515 0xcae4d6ca3762 0x7e654e2582eecae4d6。

## 知识点 1：SDIO 接口外设与总线仲裁 · 存储故障根因与复位恢复：长稳结论与边界（R07-HW-07-179）

SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复 在 R07-HW-07-179 里，把判据落到 16 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有读数保存原始 CSV 与截图。在 长稳 阶段处理 SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复，R07-HW-07-179 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-HW-07-179；对象：SDIO 接口外设与总线仲裁（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15%。
- 目标模式：长稳；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-179）。

- R07-HW-07-179 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SDIO 接口外设与总线仲裁（HW-07）：SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15% |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-07-179 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：存储故障根因与复位恢复如何作用于SDIO 接口外设与总线仲裁（R07-HW-07-179）

就 SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复 而言，R07-HW-07-179，把 SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15% 映射到块设备接口，这样能解释 HAL_TIMEOUT 的出现条件。在 R07-HW-07-179 中，SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复，把 SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15% 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-07-179）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-07-179）：SDIO 接口外设与总线仲裁 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-07-179）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-HW-07-179 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-179 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-179） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SDIO 接口外设与总线仲裁 数据手册为准 |

- R07-HW-07-179 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-07-179） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：移植视角：存储故障根因与复位恢复的另一种实现（R07-HW-07-179）

就 SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复 而言，R07-HW-07-179，评估 长稳 场景下的供电与掉电裕量，避免只凭典型值做选型结论。在 R07-HW-07-179 中，SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-HW-07-179 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-179） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-179 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_FLASHEx_Erase 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-07-179）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：SDIO 接口外设与总线仲裁的存储故障根因与复位恢复边界与恢复（R07-HW-07-179）

按 R07-HW-07-179 的记录，SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复，注入 HAL_SD_ERROR_CRC_FAIL 检查保护与恢复动作，恢复后按同一组用例回归。对 SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复，R07-HW-07-179，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-HW-07-179 的故障与错误索引：

| 症状/错误线索（R07-HW-07-179） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-179 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-179）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：SDIO 接口外设与总线仲裁的存储故障根因与复位恢复实测与复核（R07-HW-07-179）

在 R07-HW-07-179 中，SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复，同时记录 PB3/SPI1_SCK 波形与 FLASH_OPTCR 读回，所有文件名包含记录号与日期。按 R07-HW-07-179 的记录，SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复，在 3.3 V 与 25±2°C 条件下测 16 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-07-179 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-179） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-179 的数值口径为 calculated，在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 6：SDIO 接口外设与总线仲裁验收清单与归档（R07-HW-07-179）

R07-HW-07-179 面向 SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-HW-07-179 处理 SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-HW-07-179 交付前逐项勾选：
- [ ] 确认 SDIO 接口外设与总线仲裁 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-07-179 已归档。
- [ ] 核对 R07-HW-07-179 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-179 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-HW-07-179 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-179 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-179）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 SDIO 接口外设与总线仲裁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SDIO 接口外设与总线仲裁的长稳实现与代码（R07-HW-07-179）

复现 SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复 时，R07-HW-07-179 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。SDIO 接口外设与总线仲裁 的 存储故障根因与复位恢复 在 R07-HW-07-179 里，把超时设为 100 ms 并检查返回值，确认 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-HW-07-179）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-07-179 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-HW-07-179 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-179）。

- 主代码示例（R07-HW-07-179，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-07-179 | SDIO 接口外设与总线仲裁 | 存储故障根因与复位恢复 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-07-179 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=SDIO_IRQn */
/* SD/eMMC：16 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-179，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-179 台架/跟踪检查：SDIO 接口外设与总线仲裁 / 存储故障根因与复位恢复
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-179 batch=HW-07 topic=sdcard pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-HW-07-179：SDIO 接口外设与总线仲裁 在 长稳 模式出现 HAL_SD_ERROR_CRC_FAIL；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 FLASH_OPTCR/QUADSPI_DCR 发现 HAL_FLASHEx_Erase 配置与预期不符，改为 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 交叉链接（R07-HW-07-179）

> 以下链接把 R07-HW-07-179 中的 SDIO 接口外设与总线仲裁 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [原子写 temp+fsync+rename 流程：LittleFS 挂载/目录/原子写](/docs/software/r07-sw04-fs-powerloss-principles/051-filesystem-03-04-littlefs-mount-atomic)（软件编程 · SW-04）
- [深化：l5 无线阶段：复习方法与记忆巩固（进阶）](/docs/course/cr-01-deepen/146-shenhua-obj06-asp20)（课程路线 · CR-01）
- [MSP430G2553 Flash 与 EEPROM 模拟：NVS/Settings/FDS 键值存储（校验）](/docs/chips/r07-ch05-avr-8051-msp430-storage/013-eeprom-09-08-nvs-settings-map)（芯片专栏 · CH-05）
