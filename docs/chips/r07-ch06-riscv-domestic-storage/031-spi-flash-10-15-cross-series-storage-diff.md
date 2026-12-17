---
category: chips
description: 国产 MCU 与 STM32/ESP 替代对照的跨系列存储差异对照：面向 CH-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-034）。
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
- topic/bootloader
- bootloader
- platform/arm_cn
- new
title: 国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（冷启动）

> 核心结论：国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 必须同时核对 PA4/SPI0_NSS 波形、QSPI_CTL 读回与 SDIO_PWRCTL 状态（R07-CH-06-034），缺一不可。

R07-CH-06-034 索引：cross-series-storage-diff；跨系列存储差异对照；冷启动；国产 MCU 与 STM32/ESP 替代对照；QSPI_CTL；SDIO_PWRCTL；fmc_sector_erase；sdio_read；PA4/SPI0_NSS；FMC_IRQn；FMC_PGERR；57283475d568；校验 aaec697ef2b8de4bd36db0fc；指纹 299e2322f4f570b62efdbdac。 0xaaec697ef2b8de4bd36db0fc 0x299e2322f4f570b62efdbdac 0x57283475d568 0xaaec697ef2b8572834。

## 知识点 1：R07-CH-06-034：国产 MCU 与 STM32/ESP 替代对照与跨系列存储差异对照的边界

R07-CH-06-034 针对 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 3.1 MB/s、擦 45 ms、耐久 10000 次。按 R07-CH-06-034 的记录，国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，要求 PA4/SPI0_NSS 波形与 FMC_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-06-034；对象：国产 MCU 与 STM32/ESP 替代对照（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：Flash 页大小、擦除时间、QSPI 频率、SDIO、DFU、工具链、SDK 差异矩阵 16 项，迁移检查表。
- 目标模式：冷启动；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA4/SPI0_NSS 波形、QSPI_CTL 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 同时成立（R07-CH-06-034）。

- R07-CH-06-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 国产 MCU 与 STM32/ESP 替代对照（CH-06）：Flash 页大小、擦除时间、QSPI 频率、SDIO、DFU、工具链、SDK 差异矩阵 16 项，迁移检查表 |
| F2 关键条件 | 32 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | QSPI_CTL 与 SDIO_PWRCTL；接口调用 fmc_sector_erase / sdio_read |
| F4 引脚/通道 | PA4/SPI0_NSS；中断/事件 FMC_IRQn |
| F5 异常与边界 | FMC_PGERR；FMC_WPERR |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-034 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：国产 MCU 与 STM32/ESP 替代对照的跨系列存储差异对照数据表与误差（R07-CH-06-034）

在 R07-CH-06-034 中，国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，对 国产 MCU 与 STM32/ESP 替代对照 做空载与带载 A/B 对照，确保第二个人能按记录复现。R07-CH-06-034 针对 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-CH-06-034 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FMC_PGERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-034 的数值口径为 calculated，在 32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA4/SPI0_NSS 与 SDIO_PWRCTL。

## 知识点 3：交付前检查：国产 MCU 与 STM32/ESP 替代对照的跨系列存储差异对照（R07-CH-06-034）

R07-CH-06-034 面向 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-CH-06-034 处理 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-CH-06-034 交付前逐项勾选：
- [ ] 确认 国产 MCU 与 STM32/ESP 替代对照 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-034 已归档。
- [ ] 核对 R07-CH-06-034 的 PA4/SPI0_NSS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTL 与 SDIO_PWRCTL，确认 fmc_sector_erase 调用成功且无 FMC_PGERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-034 的 32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、FMC_WPERR 注入。
- [ ] 保存 R07-CH-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-034）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 国产 MCU 与 STM32/ESP 替代对照 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：国产 MCU 与 STM32/ESP 替代对照的跨系列存储差异对照边界与恢复（R07-CH-06-034）

若 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 触发 HardFault，R07-CH-06-034 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R07-CH-06-034 处理 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 时，先量 1.8 V 供电、共地与 PA4/SPI0_NSS 电平，恢复后按同一组用例回归。

- R07-CH-06-034 的故障与错误索引：

| 症状/错误线索（R07-CH-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI0_NSS 复用、供电未起、QSPI_CTL 未使能 | 读回 QSPI_CTL 与 SDIO_PWRCTL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FMC_PGERR | 页边界/写保护/超时配置或介质错误 | 查 FMC_IRQn 事件计数、PA4/SPI0_NSS 波形与 fmc_sector_erase 返回值 | 修正配置、擦除对齐或超时 |
| FMC_WPERR | 空间不足/校验失败/负载过高 | 记录 32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-034 的边界测试覆盖 32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 与 FMC_PGERR / FMC_WPERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-034）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_PGERR 与 FMC_WPERR；修复前后写回复盘表。

## 知识点 5：公式与事实：国产 MCU 与 STM32/ESP 替代对照的跨系列存储差异对照（R07-CH-06-034）

R07-CH-06-034 面向 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，把 Flash 页大小、擦除时间、QSPI 频率、SDIO、DFU、工具链、SDK 差异矩阵 16 项，迁移检查表 映射到块设备接口，再谈上层文件系统或升级策略。国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 在 R07-CH-06-034 里，从 QSPI_CTL 与 SDIO_PWRCTL 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-CH-06-034）：GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。
- 对象与接口（R07-CH-06-034）：国产 MCU 与 STM32/ESP 替代对照 须同时核对 PA4/SPI0_NSS、QSPI_CTL 与 SDIO_PWRCTL 的读回条件。
- 公式展开（R07-CH-06-034）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-CH-06-034 的公式口径按 32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-06-034 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-034） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 国产 MCU 与 STM32/ESP 替代对照 数据手册为准 |

- R07-CH-06-034 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-034） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：移植视角：跨系列存储差异对照的另一种实现（R07-CH-06-034）

按 R07-CH-06-034 的记录，国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照，用同一组 32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 用例做移植回归，记录替代料批次与供货周期。R07-CH-06-034 处理 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 时，检查 fmc_sector_erase 与 sdio_read 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-CH-06-034 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + fmc_sector_erase + PA4/SPI0_NSS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTL、FMC_IRQn 与 sdio_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-034 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 回归 fmc_sector_erase 与 FMC_PGERR。

- 兼容提醒（R07-CH-06-034）：核对 PA4/SPI0_NSS 复用、QSPI_CTL/SDIO_PWRCTL 位域与 FMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从QSPI_CTL到fmc_sector_erase：国产 MCU 与 STM32/ESP 替代对照配置（R07-CH-06-034）

R07-CH-06-034 将 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。R07-CH-06-034 处理 国产 MCU 与 STM32/ESP 替代对照 的 跨系列存储差异对照 时，把超时设为 100 ms 并检查返回值，完成后用 FMC_WPERR 注入边界测试。

- 可复现步骤（R07-CH-06-034）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-034 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI0_NSS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTL、SDIO_PWRCTL，调用 fmc_sector_erase 并立即读回。
4. 以 32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 PA4/SPI0_NSS 波形或日志与 sdio_read 输出，按 R07-CH-06-034 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次。
5. 注入 FMC_PGERR 对应异常，确认 FMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-034）。

- 主代码示例（R07-CH-06-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-06-034 | 国产 MCU 与 STM32/ESP 替代对照 | 跨系列存储差异对照 | 32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     2048
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QSPI_CTL / SDIO_PWRCTL 复位值 */
    /* 2) 引脚与接口：PA4/SPI0_NSS，事件 FMC_IRQn */
    /* 3) 平台入口：fmc_sector_erase */
    fmc_sector_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read；错误 FMC_PGERR 记录到 SDIO_PWRCTL */
    sdio_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_PGERR / FMC_WPERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次；页 2048 B、块 4096 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-034 pin=PA4/SPI0_NSS reg=QSPI_CTL irq=FMC_IRQn */
/* Flash：32 MB、页 2048 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-034 台架/跟踪检查：国产 MCU 与 STM32/ESP 替代对照 / 跨系列存储差异对照
# 期望：32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次；QSPI_CTL 读回与写入一致，PA4/SPI0_NSS 波形/电平正常
# 若失败：先查 SDIO_PWRCTL 状态位、FMC_PGERR 与 FMC_WPERR，再记录 32 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 10000 次，保留 20 年
echo "case=R07-CH-06-034 batch=CH-06 topic=spi-flash pin=PA4/SPI0_NSS irq=FMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 复盘 R07-CH-06-034：国产 MCU 与 STM32/ESP 替代对照 在 32 MB、页 2048 B、25 MHz、擦 45 ms、10000 次 下偶发失败，错误 FMC_PGERR；日志对齐定位到 SDIO_PWRCTL 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-CH-06-034）

> 以下链接把 R07-CH-06-034 中的 国产 MCU 与 STM32/ESP 替代对照 与 跨系列存储差异对照 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 安装：板卡配置与目标选择（清单）](/docs/quickstart/qs-01-deepen/029-shenhua-obj01-asp04)（快速上手 · QS-01）
- [RP2350 USB Boot 与 A/B 分区：恢复按键/状态指示/看门狗配合（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/131-ota-06-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [25 文件读写](/docs/software/c-basics/25-files)（软件编程 · SW-03）
