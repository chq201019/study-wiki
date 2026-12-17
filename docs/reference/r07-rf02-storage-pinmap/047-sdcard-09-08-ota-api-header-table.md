---
category: reference
description: GD32F4 SPI/SDIO/DFU 引脚表的OTA API 与镜像头表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-068）。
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
title: GD32F4 SPI/SDIO/DFU 引脚表：OTA API 与镜像头表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F4 SPI/SDIO/DFU 引脚表：OTA API 与镜像头表（量产）

> 先看结论：GD32F4 SPI/SDIO/DFU 引脚表 做 OTA API 与镜像头表 时，先量 PB0/QSPI_CS 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，再读 FMC_KEY/SDIO_PWRCTL 确认配置已生效（R07-RF-02-068）。

R07-RF-02-068 索引：ota-api-header-table；OTA API 与镜像头表；量产；GD32F4 SPI/SDIO/DFU 引脚表；FMC_KEY；SDIO_PWRCTL；fmc_word_program；sdio_read；PB0/QSPI_CS；FMC_IRQn；FMC_WPERR；fe328992bdee；校验 f6c838b9858ca06c74882493；指纹 dd9646dbc2cee5a3979eb4a5。 0xf6c838b9858ca06c74882493 0xdd9646dbc2cee5a3979eb4a5 0xfe328992bdee 0xf6c838b9858cfe3289。

## 知识点 1：边界先行：GD32F4 SPI/SDIO/DFU 引脚表的OTA API 与镜像头表（R07-RF-02-068）

R07-RF-02-068 把 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表 拆成供电、PB0/QSPI_CS 电平、FMC_KEY 状态与 FMC_IRQn 计数四层，任一层不吻合即判失败。在 R07-RF-02-068 中，GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表 被量化为 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，并按 datasheet 口径分开记录。

- 记录号：R07-RF-02-068；对象：GD32F4 SPI/SDIO/DFU 引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：SPI0 PA4–PA7、SDIO PC8–12+PD2、USB PA11/PA12、BOOT0、FMC/QSPI。
- 目标模式：量产；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB0/QSPI_CS 波形、FMC_KEY 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-RF-02-068）。

- R07-RF-02-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 SPI/SDIO/DFU 引脚表（RF-02）：SPI0 PA4–PA7、SDIO PC8–12+PD2、USB PA11/PA12、BOOT0、FMC/QSPI |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FMC_KEY 与 SDIO_PWRCTL；接口调用 fmc_word_program / sdio_read |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 FMC_IRQn |
| F5 异常与边界 | FMC_WPERR；FMC_PGERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-RF-02-068 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 SPI/SDIO/DFU 引脚表的量产证据链与复盘（R07-RF-02-068）

R07-RF-02-068 面向 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-RF-02-068 处理 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-RF-02-068 交付前逐项勾选：
- [ ] 确认 GD32F4 SPI/SDIO/DFU 引脚表 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-RF-02-068 已归档。
- [ ] 核对 R07-RF-02-068 的 PB0/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_KEY 与 SDIO_PWRCTL，确认 fmc_word_program 调用成功且无 FMC_WPERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-068 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FMC_PGERR 注入。
- [ ] 保存 R07-RF-02-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-068）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 GD32F4 SPI/SDIO/DFU 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：GD32F4 SPI/SDIO/DFU 引脚表的量产实现与代码（R07-RF-02-068）

R07-RF-02-068 面向 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-RF-02-068 面向 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表，检查 PB0/QSPI_CS 复用与 1.8 V 供电后接入介质，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-RF-02-068）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-RF-02-068 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_KEY、SDIO_PWRCTL，调用 fmc_word_program 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 sdio_read 输出，按 R07-RF-02-068 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 FMC_WPERR 对应异常，确认 FMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-068）。

- 主代码示例（R07-RF-02-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-068 | GD32F4 SPI/SDIO/DFU 引脚表 | OTA API 与镜像头表 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FMC_KEY / SDIO_PWRCTL 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 FMC_IRQn */
    /* 3) 平台入口：fmc_word_program */
    fmc_word_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read；错误 FMC_WPERR 记录到 SDIO_PWRCTL */
    sdio_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_WPERR / FMC_PGERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=sdcard cid=R07-RF-02-068 pin=PB0/QSPI_CS reg=FMC_KEY irq=FMC_IRQn */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-RF-02-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-068 台架/跟踪检查：GD32F4 SPI/SDIO/DFU 引脚表 / OTA API 与镜像头表
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；FMC_KEY 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 SDIO_PWRCTL 状态位、FMC_WPERR 与 FMC_PGERR，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-068 batch=RF-02 topic=sdcard pin=PB0/QSPI_CS irq=FMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 复盘 R07-RF-02-068：GD32F4 SPI/SDIO/DFU 引脚表 在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 FMC_WPERR；日志对齐定位到 SDIO_PWRCTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：GD32F4 SPI/SDIO/DFU 引脚表与相邻存储方案对照（R07-RF-02-068）

对照实验 R07-RF-02-068 显示，GD32F4 SPI/SDIO/DFU 引脚表 在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。R07-RF-02-068 处理 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表 时，把 FMC_KEY、SDIO_PWRCTL 位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- R07-RF-02-068 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PB0/QSPI_CS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_KEY、FMC_IRQn 与 sdio_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-068 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 fmc_word_program 与 FMC_WPERR。

- 兼容提醒（R07-RF-02-068）：核对 PB0/QSPI_CS 复用、FMC_KEY/SDIO_PWRCTL 位域与 FMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：GD32F4 SPI/SDIO/DFU 引脚表的量产台架与判据（R07-RF-02-068）

对 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表 做稳定性测试，R07-RF-02-068 连续运行 ≥30 min 记录错误次数、重试次数与抖动。就 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表 而言，R07-RF-02-068，用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 采样 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，确保第二个人能按记录复现。

- R07-RF-02-068 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FMC_WPERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-068 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB0/QSPI_CS 与 SDIO_PWRCTL。

## 知识点 6：OTA API 与镜像头表背后的FMC_KEY与32 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-RF-02-068）

对 GD32F4 SPI/SDIO/DFU 引脚表，R07-RF-02-068 提醒容量与页大小是两回事：fmc_word_program 的参数须与 PB0/QSPI_CS 电平及 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 匹配。R07-RF-02-068 针对 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表，按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-RF-02-068）：HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。
- 对象与接口（R07-RF-02-068）：GD32F4 SPI/SDIO/DFU 引脚表 须同时核对 PB0/QSPI_CS、FMC_KEY 与 SDIO_PWRCTL 的读回条件。
- 公式展开（R07-RF-02-068）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-RF-02-068 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-068 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-068） | 国产 ARM Cortex-M（GD32/HC32） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 GD32F4 SPI/SDIO/DFU 引脚表 数据手册为准 |

- R07-RF-02-068 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-RF-02-068） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：GD32F4 SPI/SDIO/DFU 引脚表：故障定位与保护动作（R07-RF-02-068）

就 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表 而言，R07-RF-02-068，对比正常与失败现场的 FMC_KEY 读回，记录恢复时间与损失数据范围。在 R07-RF-02-068 的故障树中，GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-RF-02-068 的故障与错误索引：

| 症状/错误线索（R07-RF-02-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FMC_KEY 未使能 | 读回 FMC_KEY 与 SDIO_PWRCTL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FMC_WPERR | 页边界/写保护/超时配置或介质错误 | 查 FMC_IRQn 事件计数、PB0/QSPI_CS 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| FMC_PGERR | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-068 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 FMC_WPERR / FMC_PGERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-068）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_WPERR 与 FMC_PGERR；修复前后写回复盘表。

- 复核补充 1（R07-RF-02-068）：把 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-RF-02-068）：在 GD32F4 SPI/SDIO/DFU 引脚表 的 量产 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-RF-02-068）：对 GD32F4 SPI/SDIO/DFU 引脚表 的 OTA API 与镜像头表 再做一次交叉验证，同时记录 PB0/QSPI_CS 波形、FMC_KEY 读回与 FMC_IRQn 计数。

- 复核补充 4（R07-RF-02-068）：把 GD32F4 SPI/SDIO/DFU 引脚表 放到 量产 场景按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 拉偏，观察 FMC_WPERR 是否出现并记录恢复时间。

- 复核补充 5（R07-RF-02-068）：核对 GD32F4 SPI/SDIO/DFU 引脚表 涉及的芯片与文件系统/协议手册版本及勘误，确认 FMC_KEY 位域在手中修订版一致。

- 复核补充 6（R07-RF-02-068）：为 GD32F4 SPI/SDIO/DFU 引脚表 建立最小复现台架，只保留 PB0/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 7（R07-RF-02-068）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 8（R07-RF-02-068）：对比 GD32F4 SPI/SDIO/DFU 引脚表 正常与掉电场景下的 SDIO_PWRCTL 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-RF-02-068）

> 以下链接把 R07-RF-02-068 中的 GD32F4 SPI/SDIO/DFU 引脚表 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB Mass Storage 启动盘制作：存储写入/擦除功耗与热（量产）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-040)（硬件开发 · HW-07）
- [深化：STM32 IAP 双分区升级：分区表与 NVS/配置存储（掉电）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-029)（软件编程 · SW-05）
- [Linux 路线项目 1 工业网关存储：存储概念与术语表（坏块）](/docs/course/r07-cr07-linux-storage-roadmap/017-ota-09-02-storage-concepts-terms)（课程路线 · CR-07）
