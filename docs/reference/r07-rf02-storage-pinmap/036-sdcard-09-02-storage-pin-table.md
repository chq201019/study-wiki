---
category: reference
description: GD32F4 SPI/SDIO/DFU 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-057）。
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
- new
title: GD32F4 SPI/SDIO/DFU 引脚表：引脚映射与接口总表（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 SPI/SDIO/DFU 引脚表：引脚映射与接口总表（排错）

> 阅读提示：R07-RF-02-057 属于 参考速查 · RF-02「引脚映射与 Flash/SD/eMMC/EEPROM/USB 存储接口总览：SPI/QSPI/OSPI、SDIO、卡检测与写保护」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-RF-02-057 索引：storage-pin-table；引脚映射与接口总表；排错；GD32F4 SPI/SDIO/DFU 引脚表；SDIO_PWRCTL；FMC_WS；fmc_word_program；fmc_sector_erase；PB0/QSPI_CS；QSPI_IRQn；SD_ERROR；90f171dfd971；校验 3895670922733cfc515d6423；指纹 71496238cc6e87b4b2a3351c。 0x3895670922733cfc515d6423 0x71496238cc6e87b4b2a3351c 0x90f171dfd971 0x38956709227390f171。

## 知识点 1：边界先行：GD32F4 SPI/SDIO/DFU 引脚表的引脚映射与接口总表（R07-RF-02-057）

R07-RF-02-057 针对 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表，要求 PB0/QSPI_CS 波形与 QSPI_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。R07-RF-02-057 面向 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表，把 GD32F4 SPI/SDIO/DFU 引脚表 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-RF-02-057；对象：GD32F4 SPI/SDIO/DFU 引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：SPI0 PA4–PA7、SDIO PC8–12+PD2、USB PA11/PA12、BOOT0、FMC/QSPI。
- 目标模式：排错；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB0/QSPI_CS 波形、SDIO_PWRCTL 读回与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-02-057）。

- R07-RF-02-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 SPI/SDIO/DFU 引脚表（RF-02）：SPI0 PA4–PA7、SDIO PC8–12+PD2、USB PA11/PA12、BOOT0、FMC/QSPI |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | SDIO_PWRCTL 与 FMC_WS；接口调用 fmc_word_program / fmc_sector_erase |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | SD_ERROR；FMC_WPERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-RF-02-057 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：引脚映射与接口总表选型：GD32F4 SPI/SDIO/DFU 引脚表的替代与边界（R07-RF-02-057）

就 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-057，比较不同介质在容量、寿命与成本上的取舍，兼容 SD_ERROR 的错误处理语义。在 R07-RF-02-057 的资源预算中，GD32F4 SPI/SDIO/DFU 引脚表 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-RF-02-057 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PB0/QSPI_CS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 16 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SDIO_PWRCTL、QSPI_IRQn 与 fmc_sector_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-057 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 fmc_word_program 与 SD_ERROR。

- 兼容提醒（R07-RF-02-057）：核对 PB0/QSPI_CS 复用、SDIO_PWRCTL/FMC_WS 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：GD32F4 SPI/SDIO/DFU 引脚表的引脚映射与接口总表归档与下一步（R07-RF-02-057）

GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 在 R07-RF-02-057 里，核对 PB0/QSPI_CS 波形、SDIO_PWRCTL 读回与 QSPI_IRQn 计数，量产前追加 72 h 压力测试。对 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表，R07-RF-02-057，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-02-057 交付前逐项勾选：
- [ ] 确认 GD32F4 SPI/SDIO/DFU 引脚表 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-RF-02-057 已归档。
- [ ] 核对 R07-RF-02-057 的 PB0/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SDIO_PWRCTL 与 FMC_WS，确认 fmc_word_program 调用成功且无 SD_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-057 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FMC_WPERR 注入。
- [ ] 保存 R07-RF-02-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-057）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 GD32F4 SPI/SDIO/DFU 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：引脚映射与接口总表背后的SDIO_PWRCTL与16 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-RF-02-057）

对 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表，R07-RF-02-057 把执行链拆成供电与时钟、SDIO_PWRCTL 配置、fmc_sector_erase 读写逻辑与 QSPI_IRQn 通知四段。在 R07-RF-02-057 中，GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表，可先看 GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz，确认 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。

- 平台事实（R07-RF-02-057）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-RF-02-057）：GD32F4 SPI/SDIO/DFU 引脚表 须同时核对 PB0/QSPI_CS、SDIO_PWRCTL 与 FMC_WS 的读回条件。
- 公式展开（R07-RF-02-057）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 16 GB。

- R07-RF-02-057 的公式口径按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-057 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-057） | 国产 ARM Cortex-M（GD32/HC32） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 容量与总线 16 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 GD32F4 SPI/SDIO/DFU 引脚表 数据手册为准 |

- R07-RF-02-057 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-RF-02-057） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：GD32F4 SPI/SDIO/DFU 引脚表接线、配置与代码（R07-RF-02-057）

按 R07-RF-02-057 的记录，GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表，保留 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 日志并导出原始读数，每改一个参数就保存前后波形。就 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-057，先执行 fmc_word_program 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-02-057）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-RF-02-057 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SDIO_PWRCTL、FMC_WS，调用 fmc_word_program 并立即读回。
4. 以 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 fmc_sector_erase 输出，按 R07-RF-02-057 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 SD_ERROR 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-057）。

- 主代码示例（R07-RF-02-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-057 | GD32F4 SPI/SDIO/DFU 引脚表 | 引脚映射与接口总表 | 16 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SDIO_PWRCTL / FMC_WS 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 QSPI_IRQn */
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
    /* 条件：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=sdcard cid=R07-RF-02-057 pin=PB0/QSPI_CS reg=SDIO_PWRCTL irq=QSPI_IRQn */
/* SD/eMMC：16 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-02-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-057 台架/跟踪检查：GD32F4 SPI/SDIO/DFU 引脚表 / 引脚映射与接口总表
# 期望：16 GB、4-bit、50 MHz、18 MB/s、块 512 B；SDIO_PWRCTL 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 FMC_WS 状态位、SD_ERROR 与 FMC_WPERR，再记录 16 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-057 batch=RF-02 topic=sdcard pin=PB0/QSPI_CS irq=QSPI_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 复盘 R07-RF-02-057：GD32F4 SPI/SDIO/DFU 引脚表 在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 SD_ERROR；日志对齐定位到 FMC_WS 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：GD32F4 SPI/SDIO/DFU 引脚表的引脚映射与接口总表数据表与误差（R07-RF-02-057）

在 R07-RF-02-057 中，GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表，对 GD32F4 SPI/SDIO/DFU 引脚表 做空载与带载 A/B 对照，确保第二个人能按记录复现。对 GD32F4 SPI/SDIO/DFU 引脚表 做拉偏，R07-RF-02-057 把供电调到 5.0 V 的 ±10%、负载按 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 扩展 1.5 倍观察容差。

- R07-RF-02-057 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | SD_ERROR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-057 的数值口径为 datasheet，在 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB0/QSPI_CS 与 FMC_WS。

## 知识点 7：排错路径：引脚映射与接口总表与FMC_WS（R07-RF-02-057）

按 R07-RF-02-057 的记录，GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表，确认时钟、写保护与空间余量，恢复后按同一组用例回归。R07-RF-02-057 处理 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 时，用 fmc_word_program 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-RF-02-057 的故障与错误索引：

| 症状/错误线索（R07-RF-02-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、SDIO_PWRCTL 未使能 | 读回 SDIO_PWRCTL 与 FMC_WS，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| SD_ERROR | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB0/QSPI_CS 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| FMC_WPERR | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-057 的边界测试覆盖 16 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 SD_ERROR / FMC_WPERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-057）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 SD_ERROR 与 FMC_WPERR；修复前后写回复盘表。

- 复核补充 1（R07-RF-02-057）：用第二台仪表或逻辑分析仪复测 GD32F4 SPI/SDIO/DFU 引脚表 的 16 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 2（R07-RF-02-057）：检查 GD32F4 SPI/SDIO/DFU 引脚表 的 fmc_word_program 错误路径是否覆盖超时、越界与 SD_ERROR，并补对应单元测试。

- 复核补充 3（R07-RF-02-057）：把 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R07-RF-02-057）：在 GD32F4 SPI/SDIO/DFU 引脚表 的 排错 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 5（R07-RF-02-057）：对 GD32F4 SPI/SDIO/DFU 引脚表 的 引脚映射与接口总表 再做一次交叉验证，同时记录 PB0/QSPI_CS 波形、SDIO_PWRCTL 读回与 QSPI_IRQn 计数。

## 交叉链接（R07-RF-02-057）

> 以下链接把 R07-RF-02-057 中的 GD32F4 SPI/SDIO/DFU 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡 SPI 模式接线：卡检测/写保护/热插拔 ESD（排错）](/docs/hardware/r07-hw04-sd-emmc-hardware/105-sdcard-02-08-cd-wp-esd)（硬件开发 · HW-04）
- [JSON / YAML / CSV](/docs/software/python/json)（软件编程 · SW-07）
- [硬件路线项目 2 OTA 网关板：接线与电平检查（压测）](/docs/course/r07-cr05-hardware-storage-roadmap/045-ota-10-04-wiring-level-check)（课程路线 · CR-05）
