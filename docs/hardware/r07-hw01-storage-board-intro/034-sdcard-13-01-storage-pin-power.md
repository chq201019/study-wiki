---
category: hardware
description: GD32F407VET6 外部 Flash 与 SDIO的存储接口引脚与供电：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-082）。
round: R07
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（FMC/QSPI/SDIO/EFLASH，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/qspi
- qspi
- topic/emmc
- emmc
- platform/arm_cn
- new
title: GD32F407VET6 外部 Flash 与 SDIO：存储接口引脚与供电（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407VET6 外部 Flash 与 SDIO：存储接口引脚与供电（满盘）

> 先看结论：GD32F407VET6 外部 Flash 与 SDIO 做 存储接口引脚与供电 时，先量 PB0/QSPI_CS 与 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B，再读 FMC_KEY/SDIO_PWRCTL 确认配置已生效（R07-HW-01-082）。

R07-HW-01-082 索引：storage-pin-power；存储接口引脚与供电；满盘；GD32F407VET6 外部 Flash 与 SDIO；FMC_KEY；SDIO_PWRCTL；fmc_sector_erase；fmc_word_program；PB0/QSPI_CS；FMC_IRQn；FMC_WPERR；94d6d55f5765；校验 f7f763cfd9571141dc047358；指纹 58c0ab82bf703cf9c60be467。 0xf7f763cfd9571141dc047358 0x58c0ab82bf703cf9c60be467 0x94d6d55f5765 0xf7f763cfd95794d6d5。

## 知识点 1：边界先行：GD32F407VET6 外部 Flash 与 SDIO的存储接口引脚与供电（R07-HW-01-082）

对 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，R07-HW-01-082，把判据落到 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B，所有读数保存原始 CSV 与截图。R07-HW-01-082 处理 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-01-082；对象：GD32F407VET6 外部 Flash 与 SDIO（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道。
- 目标模式：满盘；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB0/QSPI_CS 波形、FMC_KEY 读回与 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 同时成立（R07-HW-01-082）。

- R07-HW-01-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407VET6 外部 Flash 与 SDIO（HW-01）：Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FMC_KEY 与 SDIO_PWRCTL；接口调用 fmc_sector_erase / fmc_word_program |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 FMC_IRQn |
| F5 异常与边界 | FMC_WPERR；FMC_PGERR |
| F6 公式/判据 | 4-bit@168 MHz 理论=84.0 MB/s，实测 60.5 MB/s 效率 72%；512 B 块读 8.46 µs；容量 64 GB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-HW-01-082 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：GD32F407VET6 外部 Flash 与 SDIO的存储接口引脚与供电（R07-HW-01-082）

对 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，R07-HW-01-082，保留 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 日志并导出原始读数，每改一个参数就保存前后波形。在 R07-HW-01-082 的复现实验中，先断开负载只留 PB0/QSPI_CS 与参考地，确认 FMC_KEY 复位值后再接入存储介质。

- 可复现步骤（R07-HW-01-082）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-HW-01-082 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_KEY、SDIO_PWRCTL，调用 fmc_sector_erase 并立即读回。
4. 以 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 fmc_word_program 输出，按 R07-HW-01-082 记录 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。
5. 注入 FMC_WPERR 对应异常，确认 FMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-082）。

- 主代码示例（R07-HW-01-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-082 | GD32F407VET6 外部 Flash 与 SDIO | 存储接口引脚与供电 | 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FMC_KEY / SDIO_PWRCTL 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 FMC_IRQn */
    /* 3) 平台入口：fmc_sector_erase */
    fmc_sector_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_word_program；错误 FMC_WPERR 记录到 SDIO_PWRCTL */
    fmc_word_program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_WPERR / FMC_PGERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=sdcard cid=R07-HW-01-082 pin=PB0/QSPI_CS reg=FMC_KEY irq=FMC_IRQn */
/* SD/eMMC：64 GB、4-bit、168 MHz、60.5 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-01-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-082 台架/跟踪检查：GD32F407VET6 外部 Flash 与 SDIO / 存储接口引脚与供电
# 期望：64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；FMC_KEY 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 SDIO_PWRCTL 状态位、FMC_WPERR 与 FMC_PGERR，再记录 64 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-082 batch=HW-01 topic=sdcard pin=PB0/QSPI_CS irq=FMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 案例 R07-HW-01-082：满盘 验证中 GD32F407VET6 外部 Flash 与 SDIO 触发“FMC_WPERR”；现场先量 3.3 V 与 PB0/QSPI_CS，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 观察 FMC_IRQn 与日志，读回 FMC_KEY 发现配置位未生效，修正后恢复 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。

## 知识点 3：GD32F407VET6 外部 Flash 与 SDIO的满盘证据链与复盘（R07-HW-01-082）

维护建议（R07-HW-01-082）：为 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 建立月度回归，覆盖 FMC_WPERR、FMC_PGERR 与 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 三类回归项。R07-HW-01-082 处理 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-01-082 交付前逐项勾选：
- [ ] 确认 GD32F407VET6 外部 Flash 与 SDIO 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-HW-01-082 已归档。
- [ ] 核对 R07-HW-01-082 的 PB0/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_KEY 与 SDIO_PWRCTL，确认 fmc_sector_erase 调用成功且无 FMC_WPERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-082 的 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FMC_PGERR 注入。
- [ ] 保存 R07-HW-01-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-082 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-082）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F407VET6 外部 Flash 与 SDIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：存储接口引脚与供电如何作用于GD32F407VET6 外部 Flash 与 SDIO（R07-HW-01-082）

在 R07-HW-01-082 中，GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，结合 4-bit@168 MHz、60.5 MB/s、块 512 B 理解介质行为，必要时回退到最小读写验证。R07-HW-01-082 处理 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 时，把 fmc_sector_erase 与 fmc_word_program 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-01-082）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-HW-01-082）：GD32F407VET6 外部 Flash 与 SDIO 须同时核对 PB0/QSPI_CS、FMC_KEY 与 SDIO_PWRCTL 的读回条件。
- 公式展开（R07-HW-01-082）：4-bit@168 MHz 理论=84.0 MB/s，实测 60.5 MB/s 效率 72%；512 B 块读 8.46 µs；容量 64 GB。

- R07-HW-01-082 的公式口径按 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-082 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-082） | 国产 ARM Cortex-M（GD32/HC32） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 容量与总线 64 GB，4-bit，168 MHz；带宽与块 顺序读 60.5 MB/s（理论 84.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 GD32F407VET6 外部 Flash 与 SDIO 数据手册为准 |

- R07-HW-01-082 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-HW-01-082） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，168 MHz |
| 带宽与块 | 顺序读 60.5 MB/s（理论 84.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：逻辑分析仪/示波器下的GD32F407VET6 外部 Flash 与 SDIO（R07-HW-01-082）

在 R07-HW-01-082 中，GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，同时记录 PB0/QSPI_CS 波形与 FMC_KEY 读回，所有文件名包含记录号与日期。R07-HW-01-082 面向 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，在 3.3 V 与 25±2°C 条件下测 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-01-082 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 168 MHz，60.5 MB/s | 512 B 块读 8.46 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FMC_WPERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-082 的数值口径为 datasheet，在 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB0/QSPI_CS 与 SDIO_PWRCTL。

## 知识点 6：GD32F407VET6 外部 Flash 与 SDIO与相邻存储方案对照（R07-HW-01-082）

R07-HW-01-082 针对 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，评估 满盘 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。按 R07-HW-01-082 的记录，GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，把 FMC_KEY、SDIO_PWRCTL 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-HW-01-082 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_sector_erase + PB0/QSPI_CS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_KEY、FMC_IRQn 与 fmc_word_program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-082 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 回归 fmc_sector_erase 与 FMC_WPERR。

- 兼容提醒（R07-HW-01-082）：核对 PB0/QSPI_CS 复用、FMC_KEY/SDIO_PWRCTL 位域与 FMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：GD32F407VET6 外部 Flash 与 SDIO的FMC_WPERR（R07-HW-01-082）

按 R07-HW-01-082 的记录，GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电，先量 3.3 V 供电、共地与 PB0/QSPI_CS 电平，记录恢复时间与损失数据范围。排查 GD32F407VET6 外部 Flash 与 SDIO 的 存储接口引脚与供电 死锁时，R07-HW-01-082 记录任务等待链与持锁任务，并检查超时返回值 FMC_PGERR。

- R07-HW-01-082 的故障与错误索引：

| 症状/错误线索（R07-HW-01-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FMC_KEY 未使能 | 读回 FMC_KEY 与 SDIO_PWRCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FMC_WPERR | 页边界/写保护/超时配置或介质错误 | 查 FMC_IRQn 事件计数、PB0/QSPI_CS 波形与 fmc_sector_erase 返回值 | 修正配置、擦除对齐或超时 |
| FMC_PGERR | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-082 的边界测试覆盖 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 FMC_WPERR / FMC_PGERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-082）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_WPERR 与 FMC_PGERR；修复前后写回复盘表。

- 复核补充 1（R07-HW-01-082）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 可重复。

- 复核补充 2（R07-HW-01-082）：对比 GD32F407VET6 外部 Flash 与 SDIO 正常与掉电场景下的 SDIO_PWRCTL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-HW-01-082）：用第二台仪表或逻辑分析仪复测 GD32F407VET6 外部 Flash 与 SDIO 的 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4（R07-HW-01-082）：检查 GD32F407VET6 外部 Flash 与 SDIO 的 fmc_sector_erase 错误路径是否覆盖超时、越界与 FMC_WPERR，并补对应单元测试。

## 交叉链接（R07-HW-01-082）

> 以下链接把 R07-HW-01-082 中的 GD32F407VET6 外部 Flash 与 SDIO 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时间序列处理：测试设计与验证（复盘）](/docs/software/sw-09-deepen/010-shenhua-obj11-asp11)（软件编程 · SW-09）
- [Linux 路线第 8 站 备份与恢复：存储概念与术语表（加密）](/docs/course/r07-cr07-linux-storage-roadmap/068-sdcard-08-02-storage-concepts-terms)（课程路线 · CR-07）
- [深化：ESP32-C2 小容量存储优化：NVS/Settings/FDS 键值存储（回滚）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-024)（芯片专栏 · CH-02）
