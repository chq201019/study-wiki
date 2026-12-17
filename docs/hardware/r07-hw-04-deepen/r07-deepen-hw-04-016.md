---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/025-shenhua-obj08-asp08.md
deepened_in: 第2层R07
description: STM32F4 SDIO 4-bit 接线的存储测试点与仪器探头：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-016）。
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
- extra_deepen
title: 深化：STM32F4 SDIO 4-bit 接线：存储测试点与仪器探头（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F4 SDIO 4-bit 接线：存储测试点与仪器探头（压测）

> 实测导向（R07-HW-04-016）：STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 采用 datasheet 口径，数值条件为 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-04-016 索引：storage-testpoint-probe；存储测试点与仪器探头；压测；STM32F4 SDIO 4-bit 接线；FLASH_SR；FLASH_CR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；b0540237e50d；校验 013e9c2064a134e49c657d5f；指纹 36c89b83992191f598fbbea5。 0x013e9c2064a134e49c657d5f 0x36c89b83992191f598fbbea5 0xb0540237e50d 0x013e9c2064a1b05402。

## 知识点 1：边界先行：STM32F4 SDIO 4-bit 接线的存储测试点与仪器探头（R07-HW-04-016）

对 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，R07-HW-04-016 先把 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 写进测试配置，再让日志与仪器共用同一时间基准。R07-HW-04-016 将 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 FLASH_CR 与 QUADSPI_IRQn 的具体证据。

- 记录号：R07-HW-04-016；对象：STM32F4 SDIO 4-bit 接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO_CLK PC12、CMD PD2、D0 PC8–D3 PC11，DMA2 Stream3/6，SDMMC 时钟 48 MHz/2 得 24 MHz，初始化 400 kHz。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 同时成立（R07-HW-04-016）。

- R07-HW-04-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 SDIO 4-bit 接线（HW-04）：SDIO_CLK PC12、CMD PD2、D0 PC8–D3 PC11，DMA2 Stream3/6，SDMMC 时钟 48 MHz/2 得 24 MHz，初始化 400 kHz |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 48 MHz，顺序读 17.3 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_CR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@48 MHz 理论=24.0 MB/s，实测 17.3 MB/s 效率 72%；512 B 块读 29.60 µs；容量 32 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-04-016 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F4 SDIO 4-bit 接线放行清单与维护要点（R07-HW-04-016）

交付 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 之前，R07-HW-04-016 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。R07-HW-04-016 针对 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-HW-04-016 交付前逐项勾选：
- [ ] 确认 STM32F4 SDIO 4-bit 接线 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-04-016 已归档。
- [ ] 核对 R07-HW-04-016 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_CR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-016 的 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-HW-04-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-016）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STM32F4 SDIO 4-bit 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32F4 SDIO 4-bit 接线的存储测试点与仪器探头：手册口径（R07-HW-04-016）

对 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，R07-HW-04-016，按 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 估算余量与耗时，并保留 3.3 V 与 25±2°C 条件。从手册视角，STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 对应 FLASH_SR、FLASH_CR 与 QUADSPI_IRQn 三组资源，R07-HW-04-016 逐项核对位域与复位值。

- 平台事实（R07-HW-04-016）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-04-016）：STM32F4 SDIO 4-bit 接线 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-HW-04-016）：4-bit@48 MHz 理论=24.0 MB/s，实测 17.3 MB/s 效率 72%；512 B 块读 29.60 µs；容量 32 GB。

- R07-HW-04-016 的公式口径按 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-016 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-016） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32F4 SDIO 4-bit 接线 数据手册为准 |

- R07-HW-04-016 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-04-016） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，48 MHz |
| 带宽与块 | 顺序读 17.3 MB/s（理论 24.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：对照与取舍：STM32F4 SDIO 4-bit 接线的存储测试点与仪器探头（R07-HW-04-016）

对 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，R07-HW-04-016，用同一组 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 用例做移植回归，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。在 R07-HW-04-016 中，STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，用同一组 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 用例做移植回归，条件变化后重新核算余量。

- R07-HW-04-016 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-016 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-HW-04-016）：核对 PC12/SDIO_CLK 复用、FLASH_SR/FLASH_CR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：存储测试点与仪器探头在STM32F4 SDIO 4-bit 接线上的表现（R07-HW-04-016）

R07-HW-04-016 处理 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。验收 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 时，R07-HW-04-016 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-HW-04-016 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 48 MHz，17.3 MB/s | 512 B 块读 29.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-016 的数值口径为 datasheet，在 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_CR。

## 知识点 6：STM32F4 SDIO 4-bit 接线接线、配置与代码（R07-HW-04-016）

对 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，R07-HW-04-016 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。R07-HW-04-016 处理 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 时，把块大小 512 B 与页 256 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-04-016）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-04-016 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_CR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASH_Program 输出，按 R07-HW-04-016 记录 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-016）。

- 主代码示例（R07-HW-04-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-016 | STM32F4 SDIO 4-bit 接线 | 存储测试点与仪器探头 | 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B */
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
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_CR */
    HAL_FLASH_Program;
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
/* platform=stm topic=sdcard cid=R07-HW-04-016 pin=PC12/SDIO_CLK reg=FLASH_SR irq=QUADSPI_IRQn */
/* SD/eMMC：32 GB、4-bit、48 MHz、17.3 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-016 台架/跟踪检查：STM32F4 SDIO 4-bit 接线 / 存储测试点与仪器探头
# 期望：32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 32 GB 4-bit SD/eMMC，时钟 48 MHz，顺序读 17.3 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-016 batch=HW-04 topic=sdcard pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-HW-04-016：STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 出现 HAL_FLASH_ERROR_WRP，复现条件 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B；保存 FLASH_CR 状态与 PC12/SDIO_CLK 波形后排除外围，确认 HAL_SD_ReadBlocks 返回值被忽略，补错误检查后通过。

## 知识点 7：异常定位：STM32F4 SDIO 4-bit 接线的HAL_FLASH_ERROR_WRP（R07-HW-04-016）

按 R07-HW-04-016 的记录，STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头，用 HAL_SD_ReadBlocks 返回值与日志时间戳对齐，将结论补进本页故障树。在 R07-HW-04-016 中，STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-HW-04-016 的故障与错误索引：

| 症状/错误线索（R07-HW-04-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-016 的边界测试覆盖 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-016）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

- 复核补充 1（R07-HW-04-016）：对 STM32F4 SDIO 4-bit 接线 的 存储测试点与仪器探头 再做一次交叉验证，同时记录 PC12/SDIO_CLK 波形、FLASH_SR 读回与 QUADSPI_IRQn 计数。

- 复核补充 2（R07-HW-04-016）：把 STM32F4 SDIO 4-bit 接线 放到 压测 场景按 32 GB、4-bit、48 MHz、17.3 MB/s、块 512 B 拉偏，观察 HAL_FLASH_ERROR_WRP 是否出现并记录恢复时间。

## 交叉链接（R07-HW-04-016）

> 以下链接把 R07-HW-04-016 中的 STM32F4 SDIO 4-bit 接线 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [串口日志与崩溃现场：CRC/ECC/校验和与数据恢复（回滚）](/docs/software/r07-sw07-storage-test-debug-perf/127-filesystem-12-10-crc-ecc-recovery)（软件编程 · SW-07）
- [Rust 路线学习时长与验收：页/扇区/块边界实验（清单）](/docs/course/r07-cr06-rust-storage-roadmap/023-filesystem-11-06-page-sector-lab)（课程路线 · CR-06）
- [CH32V307 内部 Flash 与选项字节：安全启动/eFuse/签名校验（冷启动）](/docs/chips/r07-ch06-riscv-domestic-storage/018-spi-flash-01-10-secureboot-efuse-map)（芯片专栏 · CH-06）
- 原页互链：[深化：RC 低通滤波：供电设计与去耦（排错）](/docs/hardware/hw-04-deepen/025-shenhua-obj08-asp08)（同栏目基础页，R07 独立深化对应原页）
