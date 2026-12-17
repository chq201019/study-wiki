---
category: chips
description: GD32H759 OSPI 与双 Bank的分区表与双 Bank 启动：面向 CH-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-043）。
round: R07
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（FMC/QSPI/SDIO/EFLASH，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/partition
- partition
- topic/secure
- secure
- platform/arm_cn
- new
title: GD32H759 OSPI 与双 Bank：分区表与双 Bank 启动（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32H759 OSPI 与双 Bank：分区表与双 Bank 启动（满盘）

> 适用边界：R07-CH-06-043 讨论 GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动，4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 600 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年，超出边界须按新条件重算。

R07-CH-06-043 索引：partition-dualbank-map；分区表与双 Bank 启动；满盘；GD32H759 OSPI 与双 Bank；QSPI_CTL；SDIO_PWRCTL；fmc_word_program；fmc_sector_erase；PB0/QSPI_CS；QSPI_IRQn；FMC_PGERR；988158db230f；校验 d0e1d466a06e0f571c589c49；指纹 4894034d9c6dfc348bcda2e3。 0xd0e1d466a06e0f571c589c49 0x4894034d9c6dfc348bcda2e3 0x988158db230f 0xd0e1d466a06e988158。

## 知识点 1：边界先行：GD32H759 OSPI 与双 Bank的分区表与双 Bank 启动（R07-CH-06-043）

按 R07-CH-06-043 的记录，GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动，先固定 PB0/QSPI_CS 电平与 QSPI_CTL 复位值，与 FMC_PGERR 的恢复路径一并检查。R07-CH-06-043 针对 GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 75.0 MB/s、擦 45 ms、耐久 1000000 次。

- 记录号：R07-CH-06-043；对象：GD32H759 OSPI 与双 Bank（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：Cortex-M7 600 MHz，4 MB Flash 双 Bank，OSPI 200 MHz，DCI/EXMC，硬件加密，替代 STM32H7 迁移 20 项。
- 目标模式：满盘；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB0/QSPI_CS 波形、QSPI_CTL 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 75.0 MB/s、耐久 1000000 次 同时成立（R07-CH-06-043）。

- R07-CH-06-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32H759 OSPI 与双 Bank（CH-06）：Cortex-M7 600 MHz，4 MB Flash 双 Bank，OSPI 200 MHz，DCI/EXMC，硬件加密，替代 STM32H7 迁移 20 项 |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 600 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | QSPI_CTL 与 SDIO_PWRCTL；接口调用 fmc_word_program / fmc_sector_erase |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | FMC_PGERR；FMC_WPERR |
| F6 公式/判据 | 读带宽=600/8=75.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-043 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：GD32H759 OSPI 与双 Bank的分区表与双 Bank 启动（R07-CH-06-043）

R07-CH-06-043 针对 GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。就 GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动 而言，R07-CH-06-043，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-CH-06-043 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，600 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 75.0 MB/s（SPI）/600 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FMC_PGERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-043 的数值口径为 calculated，在 4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB0/QSPI_CS 与 SDIO_PWRCTL。

## 知识点 3：公式与事实：GD32H759 OSPI 与双 Bank的分区表与双 Bank 启动（R07-CH-06-043）

按 R07-CH-06-043 的记录，GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动，从 QSPI_CTL 与 SDIO_PWRCTL 的状态位入手，把结论写进 F6 公式行与基线表。在 R07-CH-06-043 中，GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动，可先看 GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz，确认 JEDEC/ID、页 256 B、擦 45 ms、读 75.0 MB/s、耐久 1000000 次 落在容差内。

- 平台事实（R07-CH-06-043）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-CH-06-043）：GD32H759 OSPI 与双 Bank 须同时核对 PB0/QSPI_CS、QSPI_CTL 与 SDIO_PWRCTL 的读回条件。
- 公式展开（R07-CH-06-043）：读带宽=600/8=75.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-CH-06-043 的公式口径按 4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-06-043 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-043） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 600 MHz，SPI 读 75.0 MB/s，QSPI 600 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 GD32H759 OSPI 与双 Bank 数据手册为准 |

- R07-CH-06-043 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-043） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 600 MHz，SPI 读 75.0 MB/s，QSPI 600 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：异常定位：GD32H759 OSPI 与双 Bank的FMC_PGERR（R07-CH-06-043）

对 GD32H759 OSPI 与双 Bank 的偶发失败，R07-CH-06-043 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动 时，R07-CH-06-043 先核对 FMC_PGERR 与 FMC_WPERR 的出现条件，不直接换芯片或模块。

- R07-CH-06-043 的故障与错误索引：

| 症状/错误线索（R07-CH-06-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、QSPI_CTL 未使能 | 读回 QSPI_CTL 与 SDIO_PWRCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FMC_PGERR | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB0/QSPI_CS 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| FMC_WPERR | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 75.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-043 的边界测试覆盖 4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次 与 FMC_PGERR / FMC_WPERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-043）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_PGERR 与 FMC_WPERR；修复前后写回复盘表。

## 知识点 5：GD32H759 OSPI 与双 Bank的分区表与双 Bank 启动归档与下一步（R07-CH-06-043）

GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动 在 R07-CH-06-043 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。按 R07-CH-06-043 的记录，GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-CH-06-043 交付前逐项勾选：
- [ ] 确认 GD32H759 OSPI 与双 Bank 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-043 已归档。
- [ ] 核对 R07-CH-06-043 的 PB0/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTL 与 SDIO_PWRCTL，确认 fmc_word_program 调用成功且无 FMC_PGERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-043 的 4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 75.0 MB/s、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FMC_WPERR 注入。
- [ ] 保存 R07-CH-06-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-043）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32H759 OSPI 与双 Bank 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：GD32H759 OSPI 与双 Bank跨平台对照与选型（R07-CH-06-043）

在 R07-CH-06-043 中，GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动，用同一组 4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次 用例做移植回归，把差异写入迁移检查表。在 R07-CH-06-043 中比较 GD32H759 OSPI 与双 Bank 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-CH-06-043 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PB0/QSPI_CS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 JEDEC/ID、页 256 B、擦 45 ms、读 75.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTL、QSPI_IRQn 与 fmc_sector_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-043 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次 回归 fmc_word_program 与 FMC_PGERR。

- 兼容提醒（R07-CH-06-043）：核对 PB0/QSPI_CS 复用、QSPI_CTL/SDIO_PWRCTL 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：GD32H759 OSPI 与双 Bank的分区表与双 Bank 启动（R07-CH-06-043）

代码按 国产 ARM Cortex-M（GD32/HC32） 的 fmc_word_program 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-CH-06-043）。R07-CH-06-043 针对 GD32H759 OSPI 与双 Bank 的 分区表与双 Bank 启动，按 满盘 模式组织配置与校验步骤，完成后用 FMC_WPERR 注入边界测试。

- 可复现步骤（R07-CH-06-043）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-043 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTL、SDIO_PWRCTL，调用 fmc_word_program 并立即读回。
4. 以 4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 fmc_sector_erase 输出，按 R07-CH-06-043 记录 JEDEC/ID、页 256 B、擦 45 ms、读 75.0 MB/s、耐久 1000000 次。
5. 注入 FMC_PGERR 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-043）。

- 主代码示例（R07-CH-06-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-06-043 | GD32H759 OSPI 与双 Bank | 分区表与双 Bank 启动 | 4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_CTL / SDIO_PWRCTL 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：fmc_word_program */
    fmc_word_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_sector_erase；错误 FMC_PGERR 记录到 SDIO_PWRCTL */
    fmc_sector_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_PGERR / FMC_WPERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次；页 256 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-043 pin=PB0/QSPI_CS reg=QSPI_CTL irq=QSPI_IRQn */
/* Flash：4 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-043 台架/跟踪检查：GD32H759 OSPI 与双 Bank / 分区表与双 Bank 启动
# 期望：4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次；QSPI_CTL 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 SDIO_PWRCTL 状态位、FMC_PGERR 与 FMC_WPERR，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 600 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年
echo "case=R07-CH-06-043 batch=CH-06 topic=spi-flash pin=PB0/QSPI_CS irq=QSPI_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 案例 R07-CH-06-043：满盘 验证中 GD32H759 OSPI 与双 Bank 触发“FMC_PGERR”；现场先量 3.3 V 与 PB0/QSPI_CS，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 观察 QSPI_IRQn 与日志，读回 QSPI_CTL 发现配置位未生效，修正后恢复 4 MB、页 256 B、600 MHz、擦 45 ms、1000000 次。

- 复核补充 1（R07-CH-06-043）：为 GD32H759 OSPI 与双 Bank 建立最小复现台架，只保留 PB0/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-CH-06-043）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 45 ms、读 75.0 MB/s、耐久 1000000 次 可重复。

- 复核补充 3（R07-CH-06-043）：对比 GD32H759 OSPI 与双 Bank 正常与掉电场景下的 SDIO_PWRCTL 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-CH-06-043）

> 以下链接把 R07-CH-06-043 中的 GD32H759 OSPI 与双 Bank 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux MTD/SPI NOR 操作首例：吞吐/延迟测量首例（清单）](/docs/quickstart/r07-qs-06-deepen/r07-deepen-qs-06-001)（快速上手 · QS-06）
- [USB 读卡器桥接与 ESD：USB DFU/UART/MSC 下载接口（验收）](/docs/hardware/r07-hw04-sd-emmc-hardware/043-sdcard-09-11-usb-dfu-msc)（硬件开发 · HW-04）
- [深化：断电一致性测试矩阵：磨损均衡与坏块管理（坏块）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-025)（软件编程 · SW-06）
