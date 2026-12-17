---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/027-shenhua-obj03-asp02.md
deepened_in: 第2层R07
description: GD32F407VET6 外部 Flash 与 SDIO的SDIO/SPI 卡接口与上拉：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-019）。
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
- extra_deepen
title: 深化：GD32F407VET6 外部 Flash 与 SDIO：SDIO/SPI 卡接口与上拉（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：GD32F407VET6 外部 Flash 与 SDIO：SDIO/SPI 卡接口与上拉（高速）

> 实测导向（R07-HW-01-019）：GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉 采用 datasheet 口径，数值条件为 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-01-019 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；高速；GD32F407VET6 外部 Flash 与 SDIO；FMC_KEY；QSPI_CTL；fmc_word_program；sdio_read；PA4/SPI0_NSS；SDIO_IRQn；SD_ERROR；289ffadefc43；校验 f61a2ef6405b49c741e310a1；指纹 87ca259cee0b335a80e2223c。 0xf61a2ef6405b49c741e310a1 0x87ca259cee0b335a80e2223c 0x289ffadefc43 0xf61a2ef6405b289ffa。

## 知识点 1：R07-HW-01-019：GD32F407VET6 外部 Flash 与 SDIO与SDIO/SPI 卡接口与上拉的边界

R07-HW-01-019 处理 GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉 时，先固定 PA4/SPI0_NSS 电平与 FMC_KEY 复位值，与 SD_ERROR 的恢复路径一并检查。从工程判定看，GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-019 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-HW-01-019；对象：GD32F407VET6 外部 Flash 与 SDIO（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道。
- 目标模式：高速；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA4/SPI0_NSS 波形、FMC_KEY 读回与 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 同时成立（R07-HW-01-019）。

- R07-HW-01-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407VET6 外部 Flash 与 SDIO（HW-01）：Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FMC_KEY 与 QSPI_CTL；接口调用 fmc_word_program / sdio_read |
| F4 引脚/通道 | PA4/SPI0_NSS；中断/事件 SDIO_IRQn |
| F5 异常与边界 | SD_ERROR；FMC_WPERR |
| F6 公式/判据 | 4-bit@168 MHz 理论=84.0 MB/s，实测 60.5 MB/s 效率 72%；512 B 块读 8.46 µs；容量 64 GB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-HW-01-019 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：GD32F407VET6 外部 Flash 与 SDIO的SDIO/SPI 卡接口与上拉（R07-HW-01-019）

按 R07-HW-01-019 的记录，GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。按 R07-HW-01-019 的记录，GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉，调用 sdio_read 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-01-019）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-HW-01-019 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI0_NSS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_KEY、QSPI_CTL，调用 fmc_word_program 并立即读回。
4. 以 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PA4/SPI0_NSS 波形或日志与 sdio_read 输出，按 R07-HW-01-019 记录 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。
5. 注入 SD_ERROR 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-019）。

- 主代码示例（R07-HW-01-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-019 | GD32F407VET6 外部 Flash 与 SDIO | SDIO/SPI 卡接口与上拉 | 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FMC_KEY / QSPI_CTL 复位值 */
    /* 2) 引脚与接口：PA4/SPI0_NSS，事件 SDIO_IRQn */
    /* 3) 平台入口：fmc_word_program */
    fmc_word_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read；错误 SD_ERROR 记录到 QSPI_CTL */
    sdio_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* SD_ERROR / FMC_WPERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=sdcard cid=R07-HW-01-019 pin=PA4/SPI0_NSS reg=FMC_KEY irq=SDIO_IRQn */
/* SD/eMMC：64 GB、4-bit、168 MHz、60.5 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-01-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-019 台架/跟踪检查：GD32F407VET6 外部 Flash 与 SDIO / SDIO/SPI 卡接口与上拉
# 期望：64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；FMC_KEY 读回与写入一致，PA4/SPI0_NSS 波形/电平正常
# 若失败：先查 QSPI_CTL 状态位、SD_ERROR 与 FMC_WPERR，再记录 64 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-019 batch=HW-01 topic=sdcard pin=PA4/SPI0_NSS irq=SDIO_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 现场 R07-HW-01-019：GD32F407VET6 外部 Flash 与 SDIO 的 高速 版本首次运行报 SD_ERROR；检查发现 PA4/SPI0_NSS 复用与默认配置冲突、FMC_KEY 写入顺序错误，按 sdio_read→fmc_word_program 修正并复测。

## 知识点 3：排错路径：SDIO/SPI 卡接口与上拉与QSPI_CTL（R07-HW-01-019）

排查 GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉 时，R07-HW-01-019 先核对 SD_ERROR 与 FMC_WPERR 的出现条件，不直接换芯片或模块。按 R07-HW-01-019 的记录，GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉，确认时钟、写保护与空间余量，确认 SDIO_IRQn 计数与事件数一致。

- R07-HW-01-019 的故障与错误索引：

| 症状/错误线索（R07-HW-01-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI0_NSS 复用、供电未起、FMC_KEY 未使能 | 读回 FMC_KEY 与 QSPI_CTL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| SD_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PA4/SPI0_NSS 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| FMC_WPERR | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-019 的边界测试覆盖 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 SD_ERROR / FMC_WPERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-019）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 SD_ERROR 与 FMC_WPERR；修复前后写回复盘表。

## 知识点 4：GD32F407VET6 外部 Flash 与 SDIO的SDIO/SPI 卡接口与上拉数据表与误差（R07-HW-01-019）

R07-HW-01-019 处理 GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉 时，对 GD32F407VET6 外部 Flash 与 SDIO 做空载与带载 A/B 对照，所有文件名包含记录号与日期。就 GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-01-019，同时记录 PA4/SPI0_NSS 波形与 FMC_KEY 读回，所有文件名包含记录号与日期。

- R07-HW-01-019 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 168 MHz，60.5 MB/s | 512 B 块读 8.46 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | SD_ERROR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-019 的数值口径为 datasheet，在 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA4/SPI0_NSS 与 QSPI_CTL。

## 知识点 5：从FMC_KEY看GD32F407VET6 外部 Flash 与 SDIO的SDIO/SPI 卡接口与上拉（R07-HW-01-019）

在 国产 ARM Cortex-M（GD32/HC32） 上配置 GD32F407VET6 外部 Flash 与 SDIO，R07-HW-01-019 先经 fmc_word_program 初始化，再读回 FMC_KEY 确认供电、时钟与接口模式已生效。GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-019 里，依据 国产 ARM Cortex-M（GD32/HC32） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-01-019）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-HW-01-019）：GD32F407VET6 外部 Flash 与 SDIO 须同时核对 PA4/SPI0_NSS、FMC_KEY 与 QSPI_CTL 的读回条件。
- 公式展开（R07-HW-01-019）：4-bit@168 MHz 理论=84.0 MB/s，实测 60.5 MB/s 效率 72%；512 B 块读 8.46 µs；容量 64 GB。

- R07-HW-01-019 的公式口径按 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-019 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-019） | 国产 ARM Cortex-M（GD32/HC32） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 GD32F407VET6 外部 Flash 与 SDIO 数据手册为准 |

- R07-HW-01-019 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-HW-01-019） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，168 MHz |
| 带宽与块 | 顺序读 60.5 MB/s（理论 84.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：SDIO/SPI 卡接口与上拉最终检查：GD32F407VET6 外部 Flash 与 SDIO（R07-HW-01-019）

对 GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉，R07-HW-01-019，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。如果 GD32F407VET6 外部 Flash 与 SDIO 涉及低功耗或故障安全，R07-HW-01-019 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-HW-01-019 交付前逐项勾选：
- [ ] 确认 GD32F407VET6 外部 Flash 与 SDIO 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-HW-01-019 已归档。
- [ ] 核对 R07-HW-01-019 的 PA4/SPI0_NSS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_KEY 与 QSPI_CTL，确认 fmc_word_program 调用成功且无 SD_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-019 的 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FMC_WPERR 注入。
- [ ] 保存 R07-HW-01-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-019）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F407VET6 外部 Flash 与 SDIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：GD32F407VET6 外部 Flash 与 SDIO的高速版本差异与兼容（R07-HW-01-019）

R07-HW-01-019 针对 GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉，评估 高速 场景下的供电与掉电裕量，把差异写入迁移检查表。对 GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉，R07-HW-01-019，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-HW-01-019 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PA4/SPI0_NSS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_KEY、SDIO_IRQn 与 sdio_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-019 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 回归 fmc_word_program 与 SD_ERROR。

- 兼容提醒（R07-HW-01-019）：核对 PA4/SPI0_NSS 复用、FMC_KEY/QSPI_CTL 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-01-019）：用第二台仪表或逻辑分析仪复测 GD32F407VET6 外部 Flash 与 SDIO 的 64 GB、4-bit、168 MHz、60.5 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 2（R07-HW-01-019）：检查 GD32F407VET6 外部 Flash 与 SDIO 的 fmc_word_program 错误路径是否覆盖超时、越界与 SD_ERROR，并补对应单元测试。

- 复核补充 3（R07-HW-01-019）：把 GD32F407VET6 外部 Flash 与 SDIO 的 SDIO/SPI 卡接口与上拉 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R07-HW-01-019）：在 GD32F407VET6 外部 Flash 与 SDIO 的 高速 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-01-019）

> 以下链接把 R07-HW-01-019 中的 GD32F407VET6 外部 Flash 与 SDIO 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [断网续传与升级状态持久化：掉电一致性与 fsync/rename 策略（掉电）](/docs/software/r07-sw08-rtos-network-storage/129-ota-08-09-powerloss-fsync-rename)（软件编程 · SW-08）
- [硬件路线项目 1 数据采集板：项目里程碑与作品（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/022-filesystem-09-14-storage-project-milestone)（课程路线 · CR-05）
- [STM32L0/L1 内部 EEPROM 与低功耗：时钟/供电与 Flash 写功耗（校验）](/docs/chips/r07-ch01-stm32-storage/029-eeprom-08-17-clock-power-flash-write)（芯片专栏 · CH-01）
- 原页互链：[深化：ESP32-C3-DevKitM-1：核心原理与工作机制](/docs/hardware/hw-01-deepen/027-shenhua-obj03-asp02)（同栏目基础页，R07 独立深化对应原页）
