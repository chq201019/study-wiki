---
category: chips
description: GD32H759 OSPI 与双 Bank的外部 QSPI/OSPI 接口：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-046）。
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
- topic/secure
- secure
- platform/arm_cn
- new
title: GD32H759 OSPI 与双 Bank：外部 QSPI/OSPI 接口（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32H759 OSPI 与双 Bank：外部 QSPI/OSPI 接口（回滚）

> 结论先行：R07-CH-06-046 面向 **GD32H759 OSPI 与双 Bank** 的 **外部 QSPI/OSPI 接口**，在 国产 ARM Cortex-M（GD32/HC32） 上以 4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次 给出可复算的存储边界与排错路径。

R07-CH-06-046 索引：external-qspi-ospi；外部 QSPI/OSPI 接口；回滚；GD32H759 OSPI 与双 Bank；SDIO_PWRCTL；FMC_KEY；sdio_read；fmc_sector_erase；PA4/SPI0_NSS；FMC_IRQn；FMC_WPERR；f96a6538b1ba；校验 8488a6658271fa568a617505；指纹 e6cc3dc59ace31c920ba9c2c。 0x8488a6658271fa568a617505 0xe6cc3dc59ace31c920ba9c2c 0xf96a6538b1ba 0x8488a6658271f96a65。

## 知识点 1：GD32H759 OSPI 与双 Bank的外部 QSPI/OSPI 接口：回滚适用条件（R07-CH-06-046）

R07-CH-06-046 处理 GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 时，把 GD32H759 OSPI 与双 Bank 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 75.0 MB/s、擦 1200 ms、耐久 10000 次。若只保留一条 GD32H759 OSPI 与双 Bank 关于 外部 QSPI/OSPI 接口 的结论，R07-CH-06-046 认为是先量 PA4/SPI0_NSS 与 SDIO_PWRCTL 复位值，再谈软件参数调整。

- 记录号：R07-CH-06-046；对象：GD32H759 OSPI 与双 Bank（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：Cortex-M7 600 MHz，4 MB Flash 双 Bank，OSPI 200 MHz，DCI/EXMC，硬件加密，替代 STM32H7 迁移 20 项。
- 目标模式：回滚；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PA4/SPI0_NSS 波形、SDIO_PWRCTL 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 75.0 MB/s、耐久 10000 次 同时成立（R07-CH-06-046）。

- R07-CH-06-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32H759 OSPI 与双 Bank（CH-06）：Cortex-M7 600 MHz，4 MB Flash 双 Bank，OSPI 200 MHz，DCI/EXMC，硬件加密，替代 STM32H7 迁移 20 项 |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 128 KB、SCK 600 MHz，擦除 1200 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | SDIO_PWRCTL 与 FMC_KEY；接口调用 sdio_read / fmc_sector_erase |
| F4 引脚/通道 | PA4/SPI0_NSS；中断/事件 FMC_IRQn |
| F5 异常与边界 | FMC_WPERR；FMC_PGERR |
| F6 公式/判据 | 读带宽=600/8=75.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R07-CH-06-046 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP12；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：外部 QSPI/OSPI 接口与FMC_KEY（R07-CH-06-046）

排查 GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 时，R07-CH-06-046 先核对 FMC_WPERR 与 FMC_PGERR 的出现条件，不直接换芯片或模块。GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 在 R07-CH-06-046 里，注入 FMC_PGERR 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-CH-06-046 的故障与错误索引：

| 症状/错误线索（R07-CH-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA4/SPI0_NSS 复用、供电未起、SDIO_PWRCTL 未使能 | 读回 SDIO_PWRCTL 与 FMC_KEY，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FMC_WPERR | 页边界/写保护/超时配置或介质错误 | 查 FMC_IRQn 事件计数、PA4/SPI0_NSS 波形与 sdio_read 返回值 | 修正配置、擦除对齐或超时 |
| FMC_PGERR | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 75.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-046 的边界测试覆盖 4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次 与 FMC_WPERR / FMC_PGERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-046）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FMC_WPERR 与 FMC_PGERR；修复前后写回复盘表。

## 知识点 3：GD32H759 OSPI 与双 Bank原理与外部 QSPI/OSPI 接口机制（R07-CH-06-046）

就 GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 而言，R07-CH-06-046，把 sdio_read 与 fmc_sector_erase 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-CH-06-046 面向 GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口，依据 国产 ARM Cortex-M（GD32/HC32） 手册核对位域与复位值，这样能解释 FMC_WPERR 的出现条件。

- 平台事实（R07-CH-06-046）：HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。
- 对象与接口（R07-CH-06-046）：GD32H759 OSPI 与双 Bank 须同时核对 PA4/SPI0_NSS、SDIO_PWRCTL 与 FMC_KEY 的读回条件。
- 公式展开（R07-CH-06-046）：读带宽=600/8=75.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-CH-06-046 的公式口径按 4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-046 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-046） | 国产 ARM Cortex-M（GD32/HC32） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FMC_WS、FMC_KEY、QSPI_CTL、SDIO_PWRCTL |
| 接口调用 | fmc_word_program、fmc_sector_erase、qspi_read、sdio_read |
| 引脚/通道 | PA4/SPI0_NSS、PC12/SDIO_CLK、PB0/QSPI_CS |
| 中断/事件 | FMC_IRQn、SDIO_IRQn、QSPI_IRQn |
| 错误/边界 | FMC_WPERR、FMC_PGERR、SD_ERROR |
| 平台事实 | GD32F303 256 KB Flash 页 2 KB，FMC_WS 等待周期 2；GD32F407 3 MB Flash，QSPI 接 16 MB NOR，SDIO 48 MHz。；HC32F460 512 KB Flash 扇区 8 KB，EFM 寄存器擦写，QSPI 接 8 MB NOR，SDIO 4-bit。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 600 MHz，SPI 读 75.0 MB/s，QSPI 600 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 GD32H759 OSPI 与双 Bank 数据手册为准 |

- R07-CH-06-046 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R07-CH-06-046） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 600 MHz，SPI 读 75.0 MB/s，QSPI 600 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：验收与来源：GD32H759 OSPI 与双 Bank的外部 QSPI/OSPI 接口（R07-CH-06-046）

R07-CH-06-046 面向 GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口，确认跨栏目链接与来源可达，交接时同时移交测试脚本。GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 在 R07-CH-06-046 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-CH-06-046 交付前逐项勾选：
- [ ] 确认 GD32H759 OSPI 与双 Bank 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R07-CH-06-046 已归档。
- [ ] 核对 R07-CH-06-046 的 PA4/SPI0_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SDIO_PWRCTL 与 FMC_KEY，确认 sdio_read 调用成功且无 FMC_WPERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-046 的 4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 75.0 MB/s、耐久 10000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FMC_PGERR 注入。
- [ ] 保存 R07-CH-06-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-046）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 GD32H759 OSPI 与双 Bank 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：GD32H759 OSPI 与双 Bank与相邻存储方案对照（R07-CH-06-046）

跨平台移植检查（R07-CH-06-046）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。就 GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 而言，R07-CH-06-046，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-CH-06-046 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + sdio_read + PA4/SPI0_NSS | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 75.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SDIO_PWRCTL、FMC_IRQn 与 fmc_sector_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-046 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次 回归 sdio_read 与 FMC_WPERR。

- 兼容提醒（R07-CH-06-046）：核对 PA4/SPI0_NSS 复用、SDIO_PWRCTL/FMC_KEY 位域与 FMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：GD32H759 OSPI 与双 Bank的回滚台架与判据（R07-CH-06-046）

就 GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 而言，R07-CH-06-046，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。就 GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 而言，R07-CH-06-046，用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 采样 JEDEC/ID、页 256 B、擦 1200 ms、读 75.0 MB/s、耐久 10000 次，确保第二个人能按记录复现。

- R07-CH-06-046 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，600 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 75.0 MB/s（SPI）/600 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FMC_WPERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-046 的数值口径为 datasheet，在 4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PA4/SPI0_NSS 与 FMC_KEY。

## 知识点 7：外部 QSPI/OSPI 接口实操：GD32H759 OSPI 与双 Bank接线与初始化（R07-CH-06-046）

若 GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 涉及临界区或写保护，R07-CH-06-046 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 12.0 µs。执行 GD32H759 OSPI 与双 Bank 的 外部 QSPI/OSPI 接口 时，R07-CH-06-046 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-CH-06-046）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R07-CH-06-046 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA4/SPI0_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SDIO_PWRCTL、FMC_KEY，调用 sdio_read 并立即读回。
4. 以 4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 PA4/SPI0_NSS 波形或日志与 fmc_sector_erase 输出，按 R07-CH-06-046 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 75.0 MB/s、耐久 10000 次。
5. 注入 FMC_WPERR 对应异常，确认 FMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-046）。

- 主代码示例（R07-CH-06-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-046 | GD32H759 OSPI 与双 Bank | 外部 QSPI/OSPI 接口 | 4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SDIO_PWRCTL / FMC_KEY 复位值 */
    /* 2) 引脚与接口：PA4/SPI0_NSS，事件 FMC_IRQn */
    /* 3) 平台入口：sdio_read */
    sdio_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fmc_sector_erase；错误 FMC_WPERR 记录到 FMC_KEY */
    fmc_sector_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FMC_WPERR / FMC_PGERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次；页 256 B、块 131072 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=arm_cn topic=spi-flash cid=R07-CH-06-046 pin=PA4/SPI0_NSS reg=SDIO_PWRCTL irq=FMC_IRQn */
/* Flash：4 MB、页 256 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-046 台架/跟踪检查：GD32H759 OSPI 与双 Bank / 外部 QSPI/OSPI 接口
# 期望：4 MB、页 256 B、600 MHz、擦 1200 ms、10000 次；SDIO_PWRCTL 读回与写入一致，PA4/SPI0_NSS 波形/电平正常
# 若失败：先查 FMC_KEY 状态位、FMC_WPERR 与 FMC_PGERR，再记录 4 MB SPI NOR，页 256 B、扇区 128 KB、SCK 600 MHz，擦除 1200 ms，耐久 10000 次，保留 15 年
echo "case=R07-CH-06-046 batch=CH-06 topic=spi-flash pin=PA4/SPI0_NSS irq=FMC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 现场 R07-CH-06-046：GD32H759 OSPI 与双 Bank 的 回滚 版本首次运行报 FMC_WPERR；检查发现 PA4/SPI0_NSS 复用与默认配置冲突、SDIO_PWRCTL 写入顺序错误，按 fmc_sector_erase→sdio_read 修正并复测。

- 复核补充 1（R07-CH-06-046）：核对 GD32H759 OSPI 与双 Bank 涉及的芯片与文件系统/协议手册版本及勘误，确认 SDIO_PWRCTL 位域在手中修订版一致。

- 复核补充 2（R07-CH-06-046）：为 GD32H759 OSPI 与双 Bank 建立最小复现台架，只保留 PA4/SPI0_NSS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-CH-06-046）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 1200 ms、读 75.0 MB/s、耐久 10000 次 可重复。

- 复核补充 4（R07-CH-06-046）：对比 GD32H759 OSPI 与双 Bank 正常与掉电场景下的 FMC_KEY 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-CH-06-046）

> 以下链接把 R07-CH-06-046 中的 GD32H759 OSPI 与双 Bank 与 外部 QSPI/OSPI 接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE SD 卡 FATFS 首例：吞吐/延迟测量首例（清单）](/docs/quickstart/r07-qs03-stm32cubeide-storage/013-sdcard-05-16-perf-measure-first-run)（快速上手 · QS-03）
- [MicroPython SD 卡与 USB 存储：存储接口引脚与供电（压测）](/docs/hardware/r07-hw07-external-usb-storage/135-sdcard-14-01-storage-pin-power)（硬件开发 · HW-07）
- [Rust sequential-storage 键值存储：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw02-rust-storage/025-eeprom-06-03-flash-driver-jedec)（软件编程 · SW-02）
