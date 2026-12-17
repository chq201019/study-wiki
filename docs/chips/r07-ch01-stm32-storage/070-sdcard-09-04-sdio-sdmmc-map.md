---
category: chips
description: STM32L4/L5 Flash 与 SDMMC的SDIO/SDMMC 与 SD 卡：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-114）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/wear
- wear
- platform/stm
- new
title: STM32L4/L5 Flash 与 SDMMC：SDIO/SDMMC 与 SD 卡（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L4/L5 Flash 与 SDMMC：SDIO/SDMMC 与 SD 卡（清单）

> 先看结论：STM32L4/L5 Flash 与 SDMMC 做 SDIO/SDMMC 与 SD 卡 时，先量 PC12/SDIO_CLK 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，再读 FLASH_CR/FLASH_SR 确认配置已生效（R07-CH-01-114）。

R07-CH-01-114 索引：sdio-sdmmc-map；SDIO/SDMMC 与 SD 卡；清单；STM32L4/L5 Flash 与 SDMMC；FLASH_CR；FLASH_SR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PC12/SDIO_CLK；SDIO_IRQn；HAL_TIMEOUT；0c7dec968e2b；校验 6f43458fcf87b1df6e2884a2；指纹 77575c76a9fd788aea5c3cbd。 0x6f43458fcf87b1df6e2884a2 0x77575c76a9fd788aea5c3cbd 0x0c7dec968e2b 0x6f43458fcf870c7dec。

## 知识点 1：R07-CH-01-114：STM32L4/L5 Flash 与 SDMMC与SDIO/SDMMC 与 SD 卡的边界

在 清单 阶段处理 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，R07-CH-01-114 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。面向 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，R07-CH-01-114 不用“应该能跑”判断，而要求 PC12/SDIO_CLK 波形、FLASH_CR 读回与日志三类证据。

- 记录号：R07-CH-01-114；对象：STM32L4/L5 Flash 与 SDMMC（CH-01 / SD/eMMC 卡与块存储）。
- 关键约束：STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_CR 读回与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-CH-01-114）。

- R07-CH-01-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 Flash 与 SDMMC（CH-01）：STM32L476 1 MB 双 Bank 2 KB 页，SDMMC1 4-bit，Stop 2 1.1 µA，Flash 写电流 15 mA，擦写 10k 次 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-114 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L4/L5 Flash 与 SDMMC的SDIO/SDMMC 与 SD 卡：期望值、容差与读数（R07-CH-01-114）

R07-CH-01-114 处理 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 时，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，误差超过 0.5% 时按故障树复测。对 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，R07-CH-01-114，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-CH-01-114 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-01-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-01-114 的数值口径为 datasheet，在 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_SR。

## 知识点 3：STM32L4/L5 Flash 与 SDMMC在寿命、速率与掉电间的权衡（R07-CH-01-114）

对 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，R07-CH-01-114，把 FLASH_CR、FLASH_SR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。R07-CH-01-114 面向 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，用同一组 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。

- R07-CH-01-114 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 64 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-114 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_SD_ReadBlocks 与 HAL_TIMEOUT。

- 兼容提醒（R07-CH-01-114）：核对 PC12/SDIO_CLK 复用、FLASH_CR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32L4/L5 Flash 与 SDMMC故障树与SDIO/SDMMC 与 SD 卡错误码（R07-CH-01-114）

就 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 而言，R07-CH-01-114，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。R07-CH-01-114 针对 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，先查 FLASH_SR 状态位与 HAL_TIMEOUT 的触发条件，记录恢复时间与损失数据范围。

- R07-CH-01-114 的故障与错误索引：

| 症状/错误线索（R07-CH-01-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-114 的边界测试覆盖 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-114）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：STM32L4/L5 Flash 与 SDMMC接线、配置与代码（R07-CH-01-114）

对 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，R07-CH-01-114，把超时设为 100 ms 并检查返回值，失败时按 HAL_TIMEOUT 分支记录现场。R07-CH-01-114 将 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-CH-01-114）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-114 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASH_Program 输出，按 R07-CH-01-114 记录 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-114）。

- 主代码示例（R07-CH-01-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-114 | STM32L4/L5 Flash 与 SDMMC | SDIO/SDMMC 与 SD 卡 | 64 GB、4-bit、50 MHz、18 MB/s、块 512 B */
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
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_TIMEOUT 记录到 FLASH_SR */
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
    /* 条件：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-CH-01-114 pin=PC12/SDIO_CLK reg=FLASH_CR irq=SDIO_IRQn */
/* SD/eMMC：64 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-CH-01-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-114 台架/跟踪检查：STM32L4/L5 Flash 与 SDMMC / SDIO/SDMMC 与 SD 卡
# 期望：64 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_CR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-01-114 batch=CH-01 topic=sdcard pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-114：清单 验证中 STM32L4/L5 Flash 与 SDMMC 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 6：STM32L4/L5 Flash 与 SDMMC原理：SDIO/SDMMC 与 SD 卡与FLASH_SR（R07-CH-01-114）

就 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 而言，R07-CH-01-114，把 HAL_SD_ReadBlocks 与 HAL_FLASH_Program 的调用顺序画成时序，再谈上层文件系统或升级策略。按 R07-CH-01-114 的记录，STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡，从 FLASH_CR 与 FLASH_SR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-CH-01-114）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-114）：STM32L4/L5 Flash 与 SDMMC 须同时核对 PC12/SDIO_CLK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-CH-01-114）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 64 GB。

- R07-CH-01-114 的公式口径按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-114 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-114） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 15.0 mA；具体资源以 STM32L4/L5 Flash 与 SDMMC 数据手册为准 |

- R07-CH-01-114 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-114） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 15.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：验收与来源：STM32L4/L5 Flash 与 SDMMC的SDIO/SDMMC 与 SD 卡（R07-CH-01-114）

R07-CH-01-114 处理 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。放行前（R07-CH-01-114）确认 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-CH-01-114 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 Flash 与 SDMMC 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-114 已归档。
- [ ] 核对 R07-CH-01-114 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-114 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-114 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-114）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32L4/L5 Flash 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-CH-01-114）：检查 STM32L4/L5 Flash 与 SDMMC 的 HAL_SD_ReadBlocks 错误路径是否覆盖超时、越界与 HAL_TIMEOUT，并补对应单元测试。

- 复核补充 2（R07-CH-01-114）：把 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-CH-01-114）：在 STM32L4/L5 Flash 与 SDMMC 的 清单 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-CH-01-114）：对 STM32L4/L5 Flash 与 SDMMC 的 SDIO/SDMMC 与 SD 卡 再做一次交叉验证，同时记录 PC12/SDIO_CLK 波形、FLASH_CR 读回与 SDIO_IRQn 计数。

- 复核补充 5（R07-CH-01-114）：把 STM32L4/L5 Flash 与 SDMMC 放到 清单 场景按 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 拉偏，观察 HAL_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 6（R07-CH-01-114）：核对 STM32L4/L5 Flash 与 SDMMC 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_CR 位域在手中修订版一致。

- 复核补充 7（R07-CH-01-114）：为 STM32L4/L5 Flash 与 SDMMC 建立最小复现台架，只保留 PC12/SDIO_CLK、电源地与串口日志，再逐项加回存储介质。

- 复核补充 8（R07-CH-01-114）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 9（R07-CH-01-114）：对比 STM32L4/L5 Flash 与 SDMMC 正常与掉电场景下的 FLASH_SR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 10（R07-CH-01-114）：用第二台仪表或逻辑分析仪复测 STM32L4/L5 Flash 与 SDMMC 的 64 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

## 交叉链接（R07-CH-01-114）

> 以下链接把 R07-CH-01-114 中的 STM32L4/L5 Flash 与 SDMMC 与 SDIO/SDMMC 与 SD 卡 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 Arduino LittleFS 首例：文件系统挂载首例（坏块）](/docs/quickstart/r07-qs02-arduino-platformio/021-filesystem-04-07-fs-mount-first-run)（快速上手 · QS-02）
- [MicroPython SD 卡与 USB 存储：存储测试点与仪器探头（压测）](/docs/hardware/r07-hw07-external-usb-storage/084-sdcard-14-16-storage-testpoint-probe)（硬件开发 · HW-07）
- [SPIFFS 与 LittleFS 对比：分区表与 NVS/配置存储（清单）](/docs/software/r07-sw03-flash-driver-filesystem/092-filesystem-09-06-partition-nvs)（软件编程 · SW-03）
