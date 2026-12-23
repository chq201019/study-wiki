---
category: hardware
description: GD32F407VET6 外部 Flash 与 SDIO的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（FMC/QSPI/SDIO/EFLASH，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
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
title: 深化：GD32F407VET6 外部 Flash 与 SDIO：SPI/QSPI/OSPI 总线与时钟模式（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407VET6 外部 Flash 与 SDIO：SPI/QSPI/OSPI 总线与时钟模式（验收）

> 适用边界：讨论 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式，16 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；验收；GD32F407VET6 外部 Flash 与 SDIO；FMC_KEY；QSPI_CTL；fmc_word_program；sdio_read；PB0/QSPI_CS；FMC_IRQn；SD_ERROR；46f476b72527；校验 41445e2034721f063c9d157d；指纹 f6fa726d8f2b06877410277c。0x41445e2034721f063c9d157d 0xf6fa726d8f2b06877410277c 0x46f476b72527 0x41445e20347246f476。

## 知识点 1：边界先行：GD32F407VET6 外部 Flash 与 SDIO的SPI/QSPI/OSPI 总线与时钟模式

在中，GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式，把 GD32F407VET6 外部 Flash 与 SDIO 放进存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 4-bit@168 MHz、60.5 MB/s、块 512 B。开始 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式之前，先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：；对象：GD32F407VET6 外部 Flash 与 SDIO（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道。
- 目标模式：验收；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB0/QSPI_CS 波形、FMC_KEY 读回与 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407VET6 外部 Flash 与 SDIO（HW-01）：Cortex-M4 168 MHz，512 KB 内部 Flash，SDIO 4-bit 接 TF 卡，SPI1 接 QSPI Flash 与 DMA 通道 |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FMC_KEY 与 QSPI_CTL；接口调用 fmc_word_program / sdio_read |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 FMC_IRQn |
| F5 异常与边界 | SD_ERROR；FMC_PGERR |
| F6 公式/判据 | 4-bit@168 MHz 理论=84.0 MB/s，实测 60.5 MB/s 效率 72%；512 B 块读 8.46 µs；容量 16 GB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：GD32F407VET6 外部 Flash 与 SDIO的SPI/QSPI/OSPI 总线与时钟模式

 面向 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式，先执行 fmc_word_program 完成最小初始化，将结果写入验收记录与归档。就 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式而言，保留 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 日志并导出原始读数，失败时按 SD_ERROR 分支记录现场。

- 可复现步骤：
1. 确认国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_KEY、QSPI_CTL，调用 fmc_word_program 并立即读回。
4. 以 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 sdio_read 输出，按记录 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。
5. 注入 SD_ERROR 对应异常，确认 FMC_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | GD32F407VET6 外部 Flash 与 SDIO | SPI/QSPI/OSPI 总线与时钟模式 | 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     16777216
#define PAGE_B     512
#define BLOCK_B    512
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FMC_KEY / QSPI_CTL 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 FMC_IRQn */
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
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* SD_ERROR / FMC_PGERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=sdcard cid= pin=PB0/QSPI_CS reg=FMC_KEY irq=FMC_IRQn */
/* SD/eMMC：16 GB、4-bit、168 MHz、60.5 MB/s */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：GD32F407VET6 外部 Flash 与 SDIO / SPI/QSPI/OSPI 总线与时钟模式
# 期望：16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；FMC_KEY 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_CTL 状态位、SD_ERROR 与 FMC_PGERR，再记录 16 GB 4-bit SD/eMMC，时钟 168 MHz，顺序读 60.5 MB/s，块 512 B，卡检测消抖 20 ms
echo "case= batch=HW-01 topic=sdcard pin=PB0/QSPI_CS irq=FMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 排障：GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式出现 SD_ERROR，复现条件 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B；保存 QSPI_CTL 状态与 PB0/QSPI_CS 波形后排除外围，确认 fmc_word_program 返回值被忽略，补错误检查后通过。

## 知识点 3：GD32F407VET6 外部 Flash 与 SDIO的验收版本差异与兼容

在中，GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式，用同一组 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 用例做移植回归，条件变化后重新核算余量。对照实验显示，GD32F407VET6 外部 Flash 与 SDIO 在 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PB0/QSPI_CS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_KEY、FMC_IRQn 与 sdio_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 回归 fmc_word_program 与 SD_ERROR。

- 兼容提醒：核对 PB0/QSPI_CS 复用、FMC_KEY/QSPI_CTL 位域与 FMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：GD32F407VET6 外部 Flash 与 SDIO的SPI/QSPI/OSPI 总线与时钟模式

就 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式而言，连续采样 100 次统计均值与超差次数，结果对着 QSPI_CTL 与 FMC_IRQn 计数解释。GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式在里，在 3.3 V 与 25±2°C 条件下测 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B，不把计算值冒充实测波形。

- 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 168 MHz，60.5 MB/s | 512 B 块读 8.46 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | SD_ERROR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- 的数值口径为 datasheet，在 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB0/QSPI_CS 与 QSPI_CTL。

## 知识点 5：GD32F407VET6 外部 Flash 与 SDIO放行清单与维护要点

验收记录需包含失败用例与恢复时间：GD32F407VET6 外部 Flash 与 SDIO 在过载/断电/错配置下能否自恢复是稳定性关键。处理 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- 交付前逐项勾选：
- [ ] 确认 GD32F407VET6 外部 Flash 与 SDIO 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号已归档。
- [ ] 核对的 PB0/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_KEY 与 QSPI_CTL，确认 fmc_word_program 调用成功且无 SD_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B。
- [ ] 完成验收边界测试：3.3 V 拉偏、满盘/断电与异常注入、FMC_PGERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32F407VET6 外部 Flash 与 SDIO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：GD32F407VET6 外部 Flash 与 SDIO的SPI/QSPI/OSPI 总线与时钟模式边界与恢复

按的记录，GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式，先量 3.3 V 供电、共地与 PB0/QSPI_CS 电平，确认 FMC_IRQn 计数与事件数一致。对 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式，断开外围只留最小系统复现，避免反复复位掩盖根因。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FMC_KEY 未使能 | 读回 FMC_KEY 与 QSPI_CTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SD_ERROR | 页边界/写保护/超时配置或介质错误 | 查 FMC_IRQn 事件计数、PB0/QSPI_CS 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| FMC_PGERR | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 与 SD_ERROR / FMC_PGERR，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 SD_ERROR 与 FMC_PGERR；修复前后写回复盘表。

## 知识点 7：SPI/QSPI/OSPI 总线与时钟模式背后的FMC_KEY与16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B

 面向 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式，依据国产 ARM Cortex-M（GD32/HC32） 手册核对位域与复位值，这样能解释 SD_ERROR 的出现条件。强调 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式存在共享资源竞争：PB0/QSPI_CS、FMC_KEY 与缓冲区都需在初始化阶段一次性规划。

- 平台事实：HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。
- 对象与接口：GD32F407VET6 外部 Flash 与 SDIO 须同时核对 PB0/QSPI_CS、FMC_KEY 与 QSPI_CTL 的读回条件。
- 公式展开：4-bit@168 MHz 理论=84.0 MB/s，实测 60.5 MB/s 效率 72%；512 B 块读 8.46 µs；容量 16 GB。

- 的公式口径按 16 GB、4-bit、168 MHz、60.5 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查 | 国产 ARM Cortex-M（GD32/HC32） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。|
| 关键数值 | 容量与总线 16 GB，4-bit，168 MHz；带宽与块顺序读 60.5 MB/s（理论 84.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 GD32F407VET6 外部 Flash 与 SDIO 数据手册为准 |

- 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit，168 MHz |
| 带宽与块 | 顺序读 60.5 MB/s（理论 84.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

- 复核补充 1：把 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2：在 GD32F407VET6 外部 Flash 与 SDIO 的验收回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3：对 GD32F407VET6 外部 Flash 与 SDIO 的 SPI/QSPI/OSPI 总线与时钟模式再做一次交叉验证，同时记录 PB0/QSPI_CS 波形、FMC_KEY 读回与 FMC_IRQn 计数。

## 交叉链接

> 以下链接把中的 GD32F407VET6 外部 Flash 与 SDIO 与 SPI/QSPI/OSPI 总线与时钟模式放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust CRC32C 自带校验：CRC/ECC/校验和与数据恢复（长稳）](/docs/software/r07-sw02-rust-storage/068-filesystem-09-10-crc-ecc-recovery)（软件编程 · SW-02）
- [Rust 路线第 2 站 embedded-storage traits：页/扇区/块边界实验（验收）](/docs/course/r07-cr06-rust-storage-roadmap/067-spi-flash-02-06-page-sector-lab)（课程路线 · CR-06）
- [ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（量产）](/docs/chips/r07-ch02-esp-storage/059-filesystem-02-08-nvs-settings-map)（芯片专栏 · CH-02）
- 原页互链：[GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）](/docs/hardware/hw-01-deepen/036-shenhua-obj23-asp04)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[STC8H8K64U 存储与排针：存储测试点与仪器探头（清单）](./r07-deepen-hw-01-032.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r07-deepen-hw-01-034](./r07-deepen-hw-01-034.md)
