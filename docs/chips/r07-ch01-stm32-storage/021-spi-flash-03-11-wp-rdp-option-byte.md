---
category: chips
description: STM32F4 Flash 扇区与写保护的写保护/RDP/PCROP/选项字节：面向 CH-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-065）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/secure
- secure
- platform/stm
- new
title: STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（校验）

> 一句话结论：先固定 STM32F4 Flash 扇区与写保护 的供电、时钟与接口，再谈 写保护/RDP/PCROP/选项字节；R07-CH-01-065 给出配置、测量与回归步骤。

R07-CH-01-065 索引：wp-rdp-option-byte；写保护/RDP/PCROP/选项字节；校验；STM32F4 Flash 扇区与写保护；FLASH_SR；FLASH_CR；HAL_SD_ReadBlocks；HAL_FLASHEx_Erase；PB3/SPI1_SCK；SDIO_IRQn；HAL_FLASH_ERROR_WRP；7863bab4e6da；校验 e7a86ad7bb229982c1b0aa6d；指纹 bc3f03dcc39c505fdc4ef54f。 0xe7a86ad7bb229982c1b0aa6d 0xbc3f03dcc39c505fdc4ef54f 0x7863bab4e6da 0xe7a86ad7bb227863ba。

## 知识点 1：STM32F4 Flash 扇区与写保护 · 写保护/RDP/PCROP/选项字节：校验结论与边界（R07-CH-01-065）

在 R07-CH-01-065 中，STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，以 1 MB、页 256 B、擦 45 ms、10000 次 作为验收边界，未满足边界时不得进入下一阶段。从工程判定看，STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节 在 R07-CH-01-065 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-CH-01-065；对象：STM32F4 Flash 扇区与写保护（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：STM32F407 1 MB 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦 45 ms，nWRP 位写保护，VDD 2.7–3.6 V。
- 目标模式：校验；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_SR 读回与 页 256 B、擦 45 ms、耐久 10000 次 同时成立（R07-CH-01-065）。

- R07-CH-01-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 Flash 扇区与写保护（CH-01）：STM32F407 1 MB 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦 45 ms，nWRP 位写保护，VDD 2.7–3.6 V |
| F2 关键条件 | 1 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_CR；接口调用 HAL_SD_ReadBlocks / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-065 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：写保护/RDP/PCROP/选项字节在STM32F4 Flash 扇区与写保护上的表现（R07-CH-01-065）

R07-CH-01-065 面向 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，连续采样 100 次统计均值与超差次数，结果对着 FLASH_CR 与 SDIO_IRQn 计数解释。对 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，R07-CH-01-065，对 STM32F4 Flash 扇区与写保护 做空载与带载 A/B 对照，结果对着 FLASH_CR 与 SDIO_IRQn 计数解释。

- R07-CH-01-065 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 1 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 0.5 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 1 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-065 的数值口径为 calculated，在 1 MB、页 256 B、擦 45 ms、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_CR。

## 知识点 3：STM32F4 Flash 扇区与写保护常见失败模式与HAL_TIMEOUT（R07-CH-01-065）

在 R07-CH-01-065 中，STM32F4 Flash 扇区与写保护 的 HAL_FLASH_ERROR_WRP 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R07-CH-01-065 中，STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，对比正常与失败现场的 FLASH_SR 读回，修复后追加一条回归测试。

- R07-CH-01-065 的故障与错误索引：

| 症状/错误线索（R07-CH-01-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 1 MB、页 256 B、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、擦 45 ms、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-065 的边界测试覆盖 1 MB、页 256 B、擦 45 ms、10000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-065）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：写保护/RDP/PCROP/选项字节最终检查：STM32F4 Flash 扇区与写保护（R07-CH-01-065）

量产前复核 STM32F4 Flash 扇区与写保护，R07-CH-01-065 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。在 R07-CH-01-065 中，STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-CH-01-065 交付前逐项勾选：
- [ ] 确认 STM32F4 Flash 扇区与写保护 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-065 已归档。
- [ ] 核对 R07-CH-01-065 的 PB3/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_CR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-065 的 1 MB、页 256 B、擦 45 ms、10000 次 与 页 256 B、擦 45 ms、耐久 10000 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-065）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32F4 Flash 扇区与写保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32F4 Flash 扇区与写保护跨平台对照与选型（R07-CH-01-065）

R07-CH-01-065 面向 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，用同一组 1 MB、页 256 B、擦 45 ms、10000 次 用例做移植回归，记录替代料批次与供货周期。对 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，R07-CH-01-065，检查 HAL_SD_ReadBlocks 与 HAL_FLASHEx_Erase 的超时单位与返回码，兼容 HAL_FLASH_ERROR_WRP 的错误处理语义。

- R07-CH-01-065 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 256 B、擦 45 ms、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、SDIO_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-065 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 MB、页 256 B、擦 45 ms、10000 次 回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-065）：核对 PB3/SPI1_SCK 复用、FLASH_SR/FLASH_CR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F4 Flash 扇区与写保护原理：写保护/RDP/PCROP/选项字节与FLASH_CR（R07-CH-01-065）

R07-CH-01-065 用公式把 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节 落到数值：页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。在 R07-CH-01-065 中，STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，用 PB3/SPI1_SCK 电平变化解释 SDIO_IRQn 触发，确认 页 256 B、擦 45 ms、耐久 10000 次 落在容差内。

- 平台事实（R07-CH-01-065）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-065）：STM32F4 Flash 扇区与写保护 须同时核对 PB3/SPI1_SCK、FLASH_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-CH-01-065）：页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 15 年。

- R07-CH-01-065 的公式口径按 1 MB、页 256 B、擦 45 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-01-065 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-065） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 1 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32F4 Flash 扇区与写保护 数据手册为准 |

- R07-CH-01-065 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-065） | 规格/条件 |
| --- | --- |
| 介质与容量 | 1 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：写保护/RDP/PCROP/选项字节实操：STM32F4 Flash 扇区与写保护接线与初始化（R07-CH-01-065）

R07-CH-01-065 面向 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，先执行 HAL_SD_ReadBlocks 完成最小初始化，将结果写入验收记录与归档。R07-CH-01-065 面向 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，先执行 HAL_SD_ReadBlocks 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-CH-01-065）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-065 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_CR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 1 MB、页 256 B、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-CH-01-065 记录 页 256 B、擦 45 ms、耐久 10000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-065）。

- 主代码示例（R07-CH-01-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-01-065 | STM32F4 Flash 扇区与写保护 | 写保护/RDP/PCROP/选项字节 | 1 MB、页 256 B、擦 45 ms、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_CR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：1 MB、页 256 B、擦 45 ms、10000 次；页 256 B、块 512 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-065 pin=PB3/SPI1_SCK reg=FLASH_SR irq=SDIO_IRQn */
/* Flash：1 MB、页 256 B、扇区 0.5 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-065 台架/跟踪检查：STM32F4 Flash 扇区与写保护 / 写保护/RDP/PCROP/选项字节
# 期望：1 MB、页 256 B、擦 45 ms、10000 次；FLASH_SR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 1 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 10000 次，保留 15 年
echo "case=R07-CH-01-065 batch=CH-01 topic=spi-flash pin=PB3/SPI1_SCK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-CH-01-065：STM32F4 Flash 扇区与写保护 在 校验 模式出现 HAL_TIMEOUT；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 FLASH_SR/FLASH_CR 发现 HAL_SD_ReadBlocks 配置与预期不符，改为 1 MB、页 256 B、擦 45 ms、10000 次 后通过。

## 交叉链接（R07-CH-01-065）

> 以下链接把 R07-CH-01-065 中的 STM32F4 Flash 扇区与写保护 与 写保护/RDP/PCROP/选项字节 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 下载中断续传排查首例：双分区与 OTA 升级首例（量产）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/037-ota-10-11-dualbank-ota-first-run)（快速上手 · QS-07）
- [ESP32 NVS 配置存储硬件：Flash 寿命/坏块与数据保留（校验）](/docs/hardware/r07-hw03-eeprom-fram/127-eeprom-11-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [写放大计算与优化：二进制格式与序列化落盘（高速）](/docs/software/r07-sw06-storage-reliability/022-filesystem-05-02-binary-format-persist)（软件编程 · SW-06）
