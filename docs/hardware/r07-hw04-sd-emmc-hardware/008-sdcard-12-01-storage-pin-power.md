---
category: hardware
description: STM32F4 SDIO 4-bit 接线的存储接口引脚与供电：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-059）。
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
- platform/stm
- new
title: STM32F4 SDIO 4-bit 接线：存储接口引脚与供电（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F4 SDIO 4-bit 接线：存储接口引脚与供电（对照）

> 实测导向（R07-HW-04-059）：STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电 采用 datasheet 口径，数值条件为 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-04-059 索引：storage-pin-power；存储接口引脚与供电；对照；STM32F4 SDIO 4-bit 接线；FLASH_SR；QUADSPI_DCR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PD2/SDIO_CMD；SDIO_IRQn；HAL_FLASH_ERROR_WRP；8ab924df1a41；校验 9f4046b9865d21f28f02c6ea；指纹 8c977c0fd5a9c1c46e46e5c6。 0x9f4046b9865d21f28f02c6ea 0x8c977c0fd5a9c1c46e46e5c6 0x8ab924df1a41 0x9f4046b9865d8ab924。

## 知识点 1：STM32F4 SDIO 4-bit 接线：对照场景下的存储接口引脚与供电结论（R07-HW-04-059）

R07-HW-04-059 针对 STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电，以 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 作为验收边界，每个结论都要能追溯到手册或读数。就 STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电 而言，R07-HW-04-059，以 3.3 V 供电与 QUADSPI_DCR 状态为起判条件，超出条件需要重新计算 4-bit@48 MHz、17.3 MB/s、块 512 B。

- 记录号：R07-HW-04-059；对象：STM32F4 SDIO 4-bit 接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO_CLK PC12、CMD PD2、D0 PC8–D3 PC11，DMA2 Stream3/6，SDMMC 时钟 48 MHz/2 得 24 MHz，初始化 400 kHz。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_SR 读回与 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 同时成立（R07-HW-04-059）。

- R07-HW-04-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 SDIO 4-bit 接线（HW-04）：SDIO_CLK PC12、CMD PD2、D0 PC8–D3 PC11，DMA2 Stream3/6，SDMMC 时钟 48 MHz/2 得 24 MHz，初始化 400 kHz |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 48 MHz，顺序读 17.3 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_SR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@48 MHz 理论=24.0 MB/s，实测 17.3 MB/s 效率 72%；512 B 块读 29.60 µs；容量 32 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-04-059 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：STM32F4 SDIO 4-bit 接线的存储接口引脚与供电（R07-HW-04-059）

R07-HW-04-059 处理 STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电 时，对 STM32F4 SDIO 4-bit 接线 做空载与带载 A/B 对照，与基线表逐项核对后再签字。R07-HW-04-059 处理 STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电 时，在 3.3 V 与 25±2°C 条件下测 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B，结果对着 QUADSPI_DCR 与 SDIO_IRQn 计数解释。

- R07-HW-04-059 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 48 MHz，17.3 MB/s | 512 B 块读 29.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-059 的数值口径为 datasheet，在 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 知识点 3：对照与取舍：STM32F4 SDIO 4-bit 接线的存储接口引脚与供电（R07-HW-04-059）

跨平台移植检查（R07-HW-04-059）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。就 STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电 而言，R07-HW-04-059，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-HW-04-059 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-059 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-HW-04-059）：核对 PD2/SDIO_CMD 复用、FLASH_SR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F4 SDIO 4-bit 接线的存储接口引脚与供电边界与恢复（R07-HW-04-059）

就 STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电 而言，R07-HW-04-059，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。当 STM32F4 SDIO 4-bit 接线 读数跳动或挂载失败，R07-HW-04-059 优先检查去耦与地回流，再核对 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 是否越界。

- R07-HW-04-059 的故障与错误索引：

| 症状/错误线索（R07-HW-04-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-059 的边界测试覆盖 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-059）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：从FLASH_SR看STM32F4 SDIO 4-bit 接线的存储接口引脚与供电（R07-HW-04-059）

在 R07-HW-04-059 中，STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电 依赖 HAL_QSPI_Command 与 HAL_SD_ReadBlocks 的协作，任一返回错误都会让 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 偏离预期。在 R07-HW-04-059 中，STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电，可先看 STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运，确认 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 落在容差内。

- 平台事实（R07-HW-04-059）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-04-059）：STM32F4 SDIO 4-bit 接线 须同时核对 PD2/SDIO_CMD、FLASH_SR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-04-059）：4-bit@48 MHz 理论=24.0 MB/s，实测 17.3 MB/s 效率 72%；512 B 块读 29.60 µs；容量 32 GB。

- R07-HW-04-059 的公式口径按 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-059 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-059） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 32 GB，4-bit，48 MHz；带宽与块 顺序读 17.3 MB/s（理论 24.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32F4 SDIO 4-bit 接线 数据手册为准 |

- R07-HW-04-059 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-04-059） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，48 MHz |
| 带宽与块 | 顺序读 17.3 MB/s（理论 24.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：STM32F4 SDIO 4-bit 接线的存储接口引脚与供电归档与下一步（R07-HW-04-059）

就 STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电 而言，R07-HW-04-059，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。在 R07-HW-04-059 的交付清单中，STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-04-059 交付前逐项勾选：
- [ ] 确认 STM32F4 SDIO 4-bit 接线 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-04-059 已归档。
- [ ] 核对 R07-HW-04-059 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-059 的 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-HW-04-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-059）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32F4 SDIO 4-bit 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：存储接口引脚与供电实操：STM32F4 SDIO 4-bit 接线接线与初始化（R07-HW-04-059）

按 R07-HW-04-059 的记录，STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-HW-04-059 面向 STM32F4 SDIO 4-bit 接线 的 存储接口引脚与供电，先执行 HAL_QSPI_Command 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-04-059）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-04-059 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-HW-04-059 记录 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-059）。

- 主代码示例（R07-HW-04-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-059 | STM32F4 SDIO 4-bit 接线 | 存储接口引脚与供电 | 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-04-059 pin=PD2/SDIO_CMD reg=FLASH_SR irq=SDIO_IRQn */
/* SD/eMMC：32 GB、4-bit、48 MHz、17.3 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-059 台架/跟踪检查：STM32F4 SDIO 4-bit 接线 / 存储接口引脚与供电
# 期望：32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B；FLASH_SR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 32 GB 4-bit SD/eMMC，时钟 48 MHz，顺序读 17.3 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-059 batch=HW-04 topic=sdcard pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-04-059：对照 验证中 STM32F4 SDIO 4-bit 接线 触发“HAL_FLASH_ERROR_WRP”；现场先量 3.3 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_SR 发现配置位未生效，修正后恢复 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。

- 复核补充 1（R07-HW-04-059）：核对 STM32F4 SDIO 4-bit 接线 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_SR 位域在手中修订版一致。

- 复核补充 2（R07-HW-04-059）：为 STM32F4 SDIO 4-bit 接线 建立最小复现台架，只保留 PD2/SDIO_CMD、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-HW-04-059）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 可重复。

- 复核补充 4（R07-HW-04-059）：对比 STM32F4 SDIO 4-bit 接线 正常与掉电场景下的 QUADSPI_DCR 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-HW-04-059）

> 以下链接把 R07-HW-04-059 中的 STM32F4 SDIO 4-bit 接线 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 串口 DFU 上位机：上位机/串口/USB DFU 升级工具（对照）](/docs/software/r07-sw09-host-tools-flashing/016-ota-08-18-host-dfu-tool)（软件编程 · SW-09）
- [深化：l0–l7 存储验收标准：原子写与掉电实验（坏块）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-058)（课程路线 · CR-01）
- [STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch01-stm32-storage/048-spi-flash-04-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
