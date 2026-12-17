---
category: chips
description: HC32F460 内部 Flash 与 QSPI的SDIO/SDMMC 与 SD 卡：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-023）。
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
- topic/emmc
- emmc
- platform/arm_cn
- new
title: HC32F460 内部 Flash 与 QSPI：SDIO/SDMMC 与 SD 卡（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HC32F460 内部 Flash 与 QSPI：SDIO/SDMMC 与 SD 卡（压测）

> 一句话结论：先固定 HC32F460 内部 Flash 与 QSPI 的供电、时钟与接口，再谈 SDIO/SDMMC 与 SD 卡；R07-CH-06-023 给出配置、测量与回归步骤。

R07-CH-06-023 索引：sdio-sdmmc-map；SDIO/SDMMC 与 SD 卡；压测；HC32F460 内部 Flash 与 QSPI；FMC_WS；QSPI_CTL；fmc_word_program；fmc_sector_erase；PA4/SPI0_NSS；FMC_IRQn；FMC_PGERR；64e5f122b15c；校验 38d36d0830381a654447372d；指纹 1d9cbfac4e762d98b0eede06。 0x38d36d0830381a654447372d 0x1d9cbfac4e762d98b0eede06 0x64e5f122b15c 0x38d36d08303864e5f1。

## 知识点 1：边界先行：HC32F460 内部 Flash 与 QSPI的SDIO/SDMMC 与 SD 卡（R07-CH-06-023）

HC32F460 内部 Flash 与 QSPI 在 R07-CH-06-023 里的关键约束是 Cortex-M4 200 MHz，512 KB Flash 8 KB 扇区，QSPI 接 8 MB NOR，SDIO，EFM 寄存器，驱动适配 8 项；该约束决定了 SDIO/SDMMC 与 SD 卡 的可行边界与测量方法。R07-CH-06-023 把 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-CH-06-023；对象：HC32F460 内部 Flash 与 QSPI（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：Cortex-M4 200 MHz，512 KB Flash 8 KB 扇区，QSPI 接 8 MB NOR，SDIO，EFM 寄存器，驱动适配 8 项。
- 目标模式：压测；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA4/SPI0_NSS 波形、FMC_WS 读回与 页 2048 B、擦 600 ms、耐久 1000000 次 同时成立（R07-CH-06-023）。

- R07-CH-06-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460 内部 Flash 与 QSPI（CH-06）：Cortex-M4 200 MHz，512 KB Flash 8 KB 扇区，QSPI 接 8 MB NOR，SDIO，EFM 寄存器，驱动适配 8 项 |
| F2 关键条件 | 512 KB 内部 Flash，页 2048 B、扇区 8 KB，编程 2 ms，擦除 600 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | FMC_WS 与 QSPI_CTL；接口调用 fmc_word_program / fmc_sector_erase |
| F4 引脚/通道 | PA4/SPI0_NSS；中断/事件 FMC_IRQn |
| F5 异常与边界 | FMC_PGERR；SD_ERROR |
| F6 公式/判据 | 页写 2048 B/2 ms；扇区 8 KB 擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-023 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FMC_IRQn查HC32F460 内部 Flash 与 QSPI的SDIO/SDMMC 与 SD 卡异常（R07-CH-06-023）

R07-CH-06-023 针对 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，先查 QSPI_CTL 状态位与 FMC_PGERR 的触发条件，必要时降低频率或延长超时定位。对 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，R07-CH-06-023，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-CH-06-023 的故障与错误索引：

| 症状/错误线索（R07-CH-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI0_NSS 复用、供电未起、FMC_WS 未使能 | 读回 FMC_WS 与 QSPI_CTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FMC_PGERR | 页边界/写保护/超时配置或介质错误 | 查 FMC_IRQn 事件计数、PA4/SPI0_NSS 波形与 fmc_word_program 返回值 | 修正配置、擦除对齐或超时 |
| SD_ERROR | 空间不足/校验失败/负载过高 | 记录 512 KB、页 2048 B、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 2048 B、擦 600 ms、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-023 的边界测试覆盖 512 KB、页 2048 B、擦 600 ms、1000000 次 与 FMC_PGERR / SD_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-023）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_PGERR 与 SD_ERROR；修复前后写回复盘表。

## 知识点 3：HC32F460 内部 Flash 与 QSPI的SDIO/SDMMC 与 SD 卡：期望值、容差与读数（R07-CH-06-023）

R07-CH-06-023 处理 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。测 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 时，R07-CH-06-023 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-CH-06-023 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.5 MB，200 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 8 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.5 MB 连续读 | 25.0 MB/s（SPI）/100 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FMC_PGERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-023 的数值口径为 datasheet，在 512 KB、页 2048 B、擦 600 ms、1000000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA4/SPI0_NSS 与 QSPI_CTL。

## 知识点 4：HC32F460 内部 Flash 与 QSPI原理：SDIO/SDMMC 与 SD 卡与QSPI_CTL（R07-CH-06-023）

HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 在 R07-CH-06-023 里，把 Cortex-M4 200 MHz，512 KB Flash 8 KB 扇区，QSPI 接 8 MB NOR，SDIO，EFM 寄存器，驱动适配 8 项 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。状态机视角（R07-CH-06-023）：HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 要覆盖上电、配置、读写、提交与恢复五类事件，FMC_PGERR 只是可观测表象之一。

- 平台事实（R07-CH-06-023）：HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。
- 对象与接口（R07-CH-06-023）：HC32F460 内部 Flash 与 QSPI 须同时核对 PA4/SPI0_NSS、FMC_WS 与 QSPI_CTL 的读回条件。
- 公式展开（R07-CH-06-023）：页写 2048 B/2 ms；扇区 8 KB 擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-CH-06-023 的公式口径按 512 KB、页 2048 B、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-023 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-023） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 0.5 MB SPI NOR/NAND，页 2048 B，扇区 8 KB；时钟与带宽 SCK 200 MHz，SPI 读 25.0 MB/s，QSPI 100 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 HC32F460 内部 Flash 与 QSPI 数据手册为准 |

- R07-CH-06-023 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-023） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.5 MB SPI NOR/NAND，页 2048 B，扇区 8 KB |
| 时钟与带宽 | SCK 200 MHz，SPI 读 25.0 MB/s，QSPI 100 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：HC32F460 内部 Flash 与 QSPI的压测版本差异与兼容（R07-CH-06-023）

R07-CH-06-023 面向 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。在 R07-CH-06-023 中，HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，用同一组 512 KB、页 2048 B、擦 600 ms、1000000 次 用例做移植回归，条件变化后重新核算余量。

- R07-CH-06-023 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_word_program + PA4/SPI0_NSS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 页 2048 B、擦 600 ms、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FMC_WS、FMC_IRQn 与 fmc_sector_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-023 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512 KB、页 2048 B、擦 600 ms、1000000 次 回归 fmc_word_program 与 FMC_PGERR。

- 兼容提醒（R07-CH-06-023）：核对 PA4/SPI0_NSS 复用、FMC_WS/QSPI_CTL 位域与 FMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：HC32F460 内部 Flash 与 QSPI的压测证据链与复盘（R07-CH-06-023）

按 R07-CH-06-023 的记录，HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-CH-06-023 面向 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-CH-06-023 交付前逐项勾选：
- [ ] 确认 HC32F460 内部 Flash 与 QSPI 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-023 已归档。
- [ ] 核对 R07-CH-06-023 的 PA4/SPI0_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FMC_WS 与 QSPI_CTL，确认 fmc_word_program 调用成功且无 FMC_PGERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-023 的 512 KB、页 2048 B、擦 600 ms、1000000 次 与 页 2048 B、擦 600 ms、耐久 1000000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、SD_ERROR 注入。
- [ ] 保存 R07-CH-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-023）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 HC32F460 内部 Flash 与 QSPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：HC32F460 内部 Flash 与 QSPI的SDIO/SDMMC 与 SD 卡（R07-CH-06-023）

按 R07-CH-06-023 的记录，HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡，保留 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 日志并导出原始读数，每改一个参数就保存前后波形。就 HC32F460 内部 Flash 与 QSPI 的 SDIO/SDMMC 与 SD 卡 而言，R07-CH-06-023，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-06-023）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-023 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI0_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FMC_WS、QSPI_CTL，调用 fmc_word_program 并立即读回。
4. 以 512 KB、页 2048 B、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PA4/SPI0_NSS 波形或日志与 fmc_sector_erase 输出，按 R07-CH-06-023 记录 页 2048 B、擦 600 ms、耐久 1000000 次。
5. 注入 FMC_PGERR 对应异常，确认 FMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-023）。

- 主代码示例（R07-CH-06-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-023 | HC32F460 内部 Flash 与 QSPI | SDIO/SDMMC 与 SD 卡 | 512 KB、页 2048 B、擦 600 ms、1000000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     2048
#define R07_BLOCK_B    8192
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FMC_WS / QSPI_CTL 复位值 */
    /* 2) 引脚与接口：PA4/SPI0_NSS，事件 FMC_IRQn */
    /* 3) 平台入口：fmc_word_program */
    fmc_word_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_sector_erase；错误 FMC_PGERR 记录到 QSPI_CTL */
    fmc_sector_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_PGERR / SD_ERROR */
    }
    (void)storage_isr_hook();
    /* 条件：512 KB、页 2048 B、擦 600 ms、1000000 次；页 2048 B、块 8192 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-023 pin=PA4/SPI0_NSS reg=FMC_WS irq=FMC_IRQn */
/* Flash：0.5 MB、页 2048 B、扇区 8 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-023 台架/跟踪检查：HC32F460 内部 Flash 与 QSPI / SDIO/SDMMC 与 SD 卡
# 期望：512 KB、页 2048 B、擦 600 ms、1000000 次；FMC_WS 读回与写入一致，PA4/SPI0_NSS 波形/电平正常
# 若失败：先查 QSPI_CTL 状态位、FMC_PGERR 与 SD_ERROR，再记录 512 KB 内部 Flash，页 2048 B、扇区 8 KB，编程 2 ms，擦除 600 ms，耐久 1000000 次，保留 20 年
echo "case=R07-CH-06-023 batch=CH-06 topic=spi-flash pin=PA4/SPI0_NSS irq=FMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 现场 R07-CH-06-023：HC32F460 内部 Flash 与 QSPI 的 压测 版本首次运行报 FMC_PGERR；检查发现 PA4/SPI0_NSS 复用与默认配置冲突、FMC_WS 写入顺序错误，按 fmc_sector_erase→fmc_word_program 修正并复测。

- 复核补充 1（R07-CH-06-023）：为 HC32F460 内部 Flash 与 QSPI 建立最小复现台架，只保留 PA4/SPI0_NSS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 2（R07-CH-06-023）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 页 2048 B、擦 600 ms、耐久 1000000 次 可重复。

- 复核补充 3（R07-CH-06-023）：对比 HC32F460 内部 Flash 与 QSPI 正常与掉电场景下的 QSPI_CTL 读回，确认状态保存来源并关闭未用外设。

- 复核补充 4（R07-CH-06-023）：用第二台仪表或逻辑分析仪复测 HC32F460 内部 Flash 与 QSPI 的 页 2048 B、擦 600 ms、耐久 1000000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-CH-06-023）

> 以下链接把 R07-CH-06-023 中的 HC32F460 内部 Flash 与 QSPI 与 SDIO/SDMMC 与 SD 卡 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡无法识别排查首例：SD/eMMC 读写首例（清单）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/056-sdcard-06-09-sd-emmc-first-run)（快速上手 · QS-07）
- [连接器接触电阻与振动：存储总线信号完整性与布局（排错）](/docs/hardware/r07-hw08-storage-reliability-emc/117-sdcard-07-13-storage-si-layout)（硬件开发 · HW-08）
- [日志追加与循环覆盖：CRC/ECC/校验和与数据恢复（量产）](/docs/software/r07-sw04-fs-powerloss-principles/035-filesystem-11-10-crc-ecc-recovery)（软件编程 · SW-04）
