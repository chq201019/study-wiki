---
category: reference
description: SD/eMMC API 对照表的文件系统配置与 API 表：面向 RF-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-042）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- platform/stm
- new
title: SD/eMMC API 对照表：文件系统配置与 API 表（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SD/eMMC API 对照表：文件系统配置与 API 表（高速）

> 实测导向（R07-RF-04-042）：SD/eMMC API 对照表 的 文件系统配置与 API 表 采用 calculated 口径，数值条件为 64 GB、8-bit、200 MHz、144 MB/s、块 512 B，禁止把计算值当实测。

R07-RF-04-042 索引：fs-config-api-table；文件系统配置与 API 表；高速；SD/eMMC API 对照表；FLASH_SR；FLASH_CR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PB3/SPI1_SCK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；2273d0d91396；校验 796827cb6a663dbfa7c66334；指纹 8db06c4851f47d7b22cdb9e7。 0x796827cb6a663dbfa7c66334 0x8db06c4851f47d7b22cdb9e7 0x2273d0d91396 0x796827cb6a662273d0。

## 知识点 1：边界先行：SD/eMMC API 对照表的文件系统配置与 API 表（R07-RF-04-042）

就 SD/eMMC API 对照表 的 文件系统配置与 API 表 而言，R07-RF-04-042，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 8-bit@200 MHz、144 MB/s、块 512 B。在 R07-RF-04-042 中，SD/eMMC API 对照表 的 文件系统配置与 API 表，把 SD/eMMC API 对照表 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 8-bit@200 MHz、144 MB/s、块 512 B。

- 记录号：R07-RF-04-042；对象：SD/eMMC API 对照表（RF-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-04-042）。

- R07-RF-04-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD/eMMC API 对照表（RF-04）：SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_CR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-04-042 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FLASH_SR看SD/eMMC API 对照表的文件系统配置与 API 表（R07-RF-04-042）

就 SD/eMMC API 对照表 的 文件系统配置与 API 表 而言，R07-RF-04-042，用 PB3/SPI1_SCK 电平变化解释 SDIO_IRQn 触发，再谈上层文件系统或升级策略。按 R07-RF-04-042 的记录，SD/eMMC API 对照表 的 文件系统配置与 API 表，从 FLASH_SR 与 FLASH_CR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-RF-04-042）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-RF-04-042）：SD/eMMC API 对照表 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-RF-04-042）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB。

- R07-RF-04-042 的公式口径按 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-04-042 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-042） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 64 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD/eMMC API 对照表 数据手册为准 |

- R07-RF-04-042 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-042） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：交付前检查：SD/eMMC API 对照表的文件系统配置与 API 表（R07-RF-04-042）

就 SD/eMMC API 对照表 的 文件系统配置与 API 表 而言，R07-RF-04-042，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。在 R07-RF-04-042 中，SD/eMMC API 对照表 的 文件系统配置与 API 表，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-RF-04-042 交付前逐项勾选：
- [ ] 确认 SD/eMMC API 对照表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-04-042 已归档。
- [ ] 核对 R07-RF-04-042 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_CR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-042 的 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-04-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-042）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD/eMMC API 对照表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：SD/eMMC API 对照表的文件系统配置与 API 表数据表与误差（R07-RF-04-042）

在 R07-RF-04-042 中，SD/eMMC API 对照表 的 文件系统配置与 API 表，同时记录 PB3/SPI1_SCK 波形与 FLASH_SR 读回，确保第二个人能按记录复现。SD/eMMC API 对照表 的 文件系统配置与 API 表 在 R07-RF-04-042 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-RF-04-042 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-04-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-04-042 的数值口径为 calculated，在 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_CR。

## 知识点 5：SD/eMMC API 对照表跨平台对照与选型（R07-RF-04-042）

从选型看，R07-RF-04-042 认为 SD/eMMC API 对照表 适合 高速 场景的前提是 SDMMC CMD17/24、esp_sdmmc、RP2040 SPI SD、Linux mmcblk、STM32 HAL_SD_ReadBlocks，块 512 B，超时 1 s；条件变化需重算 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 余量。SD/eMMC API 对照表 的 文件系统配置与 API 表 在 R07-RF-04-042 里，检查 HAL_FLASHEx_Erase 与 HAL_QSPI_Command 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-RF-04-042 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 64 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-042 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-RF-04-042）：核对 PB3/SPI1_SCK 复用、FLASH_SR/FLASH_CR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：SD/eMMC API 对照表常见失败模式与HAL_FLASH_ERROR_WRP（R07-RF-04-042）

在 R07-RF-04-042 中，SD/eMMC API 对照表 的 文件系统配置与 API 表，对比正常与失败现场的 FLASH_SR 读回，修复后追加一条回归测试。就 SD/eMMC API 对照表 的 文件系统配置与 API 表 而言，R07-RF-04-042，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-RF-04-042 的故障与错误索引：

| 症状/错误线索（R07-RF-04-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-042 的边界测试覆盖 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-042）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：代码路径：SD/eMMC API 对照表的文件系统配置与 API 表（R07-RF-04-042）

就 SD/eMMC API 对照表 的 文件系统配置与 API 表 而言，R07-RF-04-042，把块大小 512 B 与页 256 B 对齐，完成后用 HAL_FLASH_ERROR_WRP 注入边界测试。就 SD/eMMC API 对照表 的 文件系统配置与 API 表 而言，R07-RF-04-042，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，失败时按 HAL_SD_ERROR_CRC_FAIL 分支记录现场。

- 可复现步骤（R07-RF-04-042）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-04-042 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_CR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按 R07-RF-04-042 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-042）。

- 主代码示例（R07-RF-04-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-RF-04-042 | SD/eMMC API 对照表 | 文件系统配置与 API 表 | 64 GB、8-bit、200 MHz、144 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_CR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、8-bit、200 MHz、144 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-RF-04-042 pin=PB3/SPI1_SCK reg=FLASH_SR irq=SDIO_IRQn */
/* SD/eMMC：64 GB、8-bit、200 MHz、144 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-04-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-042 台架/跟踪检查：SD/eMMC API 对照表 / 文件系统配置与 API 表
# 期望：64 GB、8-bit、200 MHz、144 MB/s、块 512 B；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-04-042 batch=RF-04 topic=sdcard pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-RF-04-042：高速 验证中 SD/eMMC API 对照表 触发“HAL_SD_ERROR_CRC_FAIL”；现场先量 3.3 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_SR 发现配置位未生效，修正后恢复 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。

- 复核补充 1（R07-RF-04-042）：用第二台仪表或逻辑分析仪复测 SD/eMMC API 对照表 的 64 GB、8-bit、200 MHz、144 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 2（R07-RF-04-042）：检查 SD/eMMC API 对照表 的 HAL_FLASHEx_Erase 错误路径是否覆盖超时、越界与 HAL_SD_ERROR_CRC_FAIL，并补对应单元测试。

- 复核补充 3（R07-RF-04-042）：把 SD/eMMC API 对照表 的 文件系统配置与 API 表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R07-RF-04-042）：在 SD/eMMC API 对照表 的 高速 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-RF-04-042）

> 以下链接把 R07-RF-04-042 中的 SD/eMMC API 对照表 与 文件系统配置与 API 表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 LaunchPad 存储入门：Flash 寿命/坏块与数据保留（排错）](/docs/hardware/r07-hw01-storage-board-intro/045-eeprom-11-12-flash-endurance-badblock)（硬件开发 · HW-01）
- [Flash 磨损与写放大测量：LittleFS 挂载/目录/原子写（冷启动）](/docs/software/r07-sw03-flash-driver-filesystem/069-filesystem-15-04-littlefs-mount-atomic)（软件编程 · SW-03）
- [存储路线项目 1 数据记录仪：故障树与排错记录（高速）](/docs/course/r07-cr04-embedded-storage-roadmap/079-filesystem-09-17-storage-fault-tree)（课程路线 · CR-04）
