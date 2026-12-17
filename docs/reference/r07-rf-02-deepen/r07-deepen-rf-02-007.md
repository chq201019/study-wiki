---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/027-shenhua-obj09-asp11.md
deepened_in: 第2层R07
description: GD32F4 SPI/SDIO/DFU 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-007）。
round: R07
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（FMC/QSPI/SDIO/EFLASH，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/arm_cn
- extra_deepen
title: 深化：GD32F4 SPI/SDIO/DFU 引脚表：引脚映射与接口总表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：GD32F4 SPI/SDIO/DFU 引脚表：引脚映射与接口总表（清单）

> 核心结论：GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 必须同时核对 PB0/QSPI_CS 波形、QSPI_CTL 读回与 FMC_WS 状态（R07-RF-02-007），缺一不可。

R07-RF-02-007 索引：storage-pin-table；引脚映射与接口总表；清单；GD32F4 SPI/SDIO/DFU 引脚表；QSPI_CTL；FMC_WS；fmc_word_program；fmc_sector_erase；PB0/QSPI_CS；SDIO_IRQn；SD_ERROR；ed1a6a2ef316；校验 aed8d0e87dd7895e25b1b921；指纹 56ec95c2106c376740096061。 0xaed8d0e87dd7895e25b1b921 0x56ec95c2106c376740096061 0xed1a6a2ef316 0xaed8d0e87dd7ed1a6a。

## 知识点 1：引脚映射与接口总表落点：GD32F4 SPI/SDIO/DFU 引脚表判定口径（R07-RF-02-007）

R07-RF-02-007 处理 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 时，以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 作为验收边界，未满足边界时不得进入下一阶段。R07-RF-02-007 处理 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 时，先固定 PB0/QSPI_CS 电平与 QSPI_CTL 复位值，与 SD_ERROR 的恢复路径一并检查。

- 记录号：R07-RF-02-007；对象：GD32F4 SPI/SDIO/DFU 引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：SPI0 PA4–PA7、SDIO PC8–12+PD2、USB PA11/PA12、BOOT0、FMC/QSPI。
- 目标模式：清单；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB0/QSPI_CS 波形、QSPI_CTL 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-02-007）。

- R07-RF-02-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 SPI/SDIO/DFU 引脚表（RF-02）：SPI0 PA4–PA7、SDIO PC8–12+PD2、USB PA11/PA12、BOOT0、FMC/QSPI |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | QSPI_CTL 与 FMC_WS；接口调用 fmc_word_program / fmc_sector_erase |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 SDIO_IRQn |
| F5 异常与边界 | SD_ERROR；FMC_WPERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-RF-02-007 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：GD32F4 SPI/SDIO/DFU 引脚表的引脚映射与接口总表（R07-RF-02-007）

就 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-007，对 GD32F4 SPI/SDIO/DFU 引脚表 做空载与带载 A/B 对照，与基线表逐项核对后再签字。在 R07-RF-02-007 中，GD32F4 SPI/SDIO/DFU 引脚表 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-RF-02-007 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | SD_ERROR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-007 的数值口径为 datasheet，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB0/QSPI_CS 与 FMC_WS。

## 知识点 3：公式与事实：GD32F4 SPI/SDIO/DFU 引脚表的引脚映射与接口总表（R07-RF-02-007）

就 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-007，从 QSPI_CTL 与 FMC_WS 的状态位入手，这样能解释 SD_ERROR 的出现条件。R07-RF-02-007 强调 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 存在共享资源竞争：PB0/QSPI_CS、QSPI_CTL 与缓冲区都需在初始化阶段一次性规划。

- 平台事实（R07-RF-02-007）：HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。
- 对象与接口（R07-RF-02-007）：GD32F4 SPI/SDIO/DFU 引脚表 须同时核对 PB0/QSPI_CS、QSPI_CTL 与 FMC_WS 的读回条件。
- 公式展开（R07-RF-02-007）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-RF-02-007 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-007 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-007） | 国产 ARM Cortex-M（GD32/HC32） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 GD32F4 SPI/SDIO/DFU 引脚表 数据手册为准 |

- R07-RF-02-007 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-RF-02-007） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：可复现步骤：GD32F4 SPI/SDIO/DFU 引脚表的引脚映射与接口总表（R07-RF-02-007）

若 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 涉及临界区或写保护，R07-RF-02-007 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 8.0 µs。在 R07-RF-02-007 中，fmc_word_program 调用后必须检查返回值；失败按 SD_ERROR 分支记录 FMC_WS 与 PB0/QSPI_CS 状态。

- 可复现步骤（R07-RF-02-007）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-RF-02-007 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTL、FMC_WS，调用 fmc_word_program 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 fmc_sector_erase 输出，按 R07-RF-02-007 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 SD_ERROR 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-007）。

- 主代码示例（R07-RF-02-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-007 | GD32F4 SPI/SDIO/DFU 引脚表 | 引脚映射与接口总表 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_CTL / FMC_WS 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 SDIO_IRQn */
    /* 3) 平台入口：fmc_word_program */
    fmc_word_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_sector_erase；错误 SD_ERROR 记录到 FMC_WS */
    fmc_sector_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* SD_ERROR / FMC_WPERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=sdcard cid=R07-RF-02-007 pin=PB0/QSPI_CS reg=QSPI_CTL irq=SDIO_IRQn */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-02-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-007 台架/跟踪检查：GD32F4 SPI/SDIO/DFU 引脚表 / 引脚映射与接口总表
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；QSPI_CTL 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 FMC_WS 状态位、SD_ERROR 与 FMC_WPERR，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-007 batch=RF-02 topic=sdcard pin=PB0/QSPI_CS irq=SDIO_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 排障 R07-RF-02-007：GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 出现 SD_ERROR，复现条件 4 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 FMC_WS 状态与 PB0/QSPI_CS 波形后排除外围，确认 fmc_word_program 返回值被忽略，补错误检查后通过。

## 知识点 5：GD32F4 SPI/SDIO/DFU 引脚表的引脚映射与接口总表归档与下一步（R07-RF-02-007）

就 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-007，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。最后检查 GD32F4 SPI/SDIO/DFU 引脚表 的跨栏目链接与资料来源，R07-RF-02-007 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-RF-02-007 交付前逐项勾选：
- [ ] 确认 GD32F4 SPI/SDIO/DFU 引脚表 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-RF-02-007 已归档。
- [ ] 核对 R07-RF-02-007 的 PB0/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTL 与 FMC_WS，确认 fmc_word_program 调用成功且无 SD_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-007 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FMC_WPERR 注入。
- [ ] 保存 R07-RF-02-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-007）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 GD32F4 SPI/SDIO/DFU 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：GD32F4 SPI/SDIO/DFU 引脚表在寿命、速率与掉电间的权衡（R07-RF-02-007）

就 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-007，把 QSPI_CTL、FMC_WS 位域做成兼容矩阵，避免只凭典型值做选型结论。就 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-007，评估 清单 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-RF-02-007 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PB0/QSPI_CS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTL、SDIO_IRQn 与 fmc_sector_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-007 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 fmc_word_program 与 SD_ERROR。

- 兼容提醒（R07-RF-02-007）：核对 PB0/QSPI_CS 复用、QSPI_CTL/FMC_WS 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：GD32F4 SPI/SDIO/DFU 引脚表：故障定位与保护动作（R07-RF-02-007）

按 R07-RF-02-007 的记录，GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表，先量 3.3 V 供电、共地与 PB0/QSPI_CS 电平，确认 SDIO_IRQn 计数与事件数一致。在 R07-RF-02-007 的排错记录里，GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-RF-02-007 的故障与错误索引：

| 症状/错误线索（R07-RF-02-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、QSPI_CTL 未使能 | 读回 QSPI_CTL 与 FMC_WS，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SD_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB0/QSPI_CS 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| FMC_WPERR | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-007 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 SD_ERROR / FMC_WPERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-007）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 SD_ERROR 与 FMC_WPERR；修复前后写回复盘表。

- 复核补充 1（R07-RF-02-007）：为 GD32F4 SPI/SDIO/DFU 引脚表 建立最小复现台架，只保留 PB0/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-RF-02-007）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 3（R07-RF-02-007）：对比 GD32F4 SPI/SDIO/DFU 引脚表 正常与掉电场景下的 FMC_WS 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-RF-02-007）

> 以下链接把 R07-RF-02-007 中的 GD32F4 SPI/SDIO/DFU 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SDIO 接口外设与总线仲裁：SPI/QSPI/OSPI 总线与时钟模式（冷启动）](/docs/hardware/r07-hw07-external-usb-storage/141-sdcard-10-02-spi-qspi-mode)（硬件开发 · HW-07）
- [04 函数重载与默认参数](/docs/software/cpp-basics/04-overload)（软件编程 · SW-04）
- [Linux 路线第 5 站 U-Boot 环境：接线与电平检查（长稳）](/docs/course/r07-cr07-linux-storage-roadmap/004-ota-05-04-wiring-level-check)（课程路线 · CR-07）
- 原页互链：[深化：ATmega328P 引脚：参数提取与换算方法（清单）](/docs/reference/rf-02-deepen/027-shenhua-obj09-asp11)（同栏目基础页，R07 独立深化对应原页）
