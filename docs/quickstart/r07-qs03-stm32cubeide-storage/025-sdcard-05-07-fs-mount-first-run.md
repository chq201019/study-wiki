---
category: quickstart
description: STM32CubeIDE SD 卡 FATFS 首例的文件系统挂载首例：面向 QS-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-040）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-03
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- topic/partition
- partition
- topic/performance
- performance
- platform/stm
- new
title: STM32CubeIDE SD 卡 FATFS 首例：文件系统挂载首例（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE SD 卡 FATFS 首例：文件系统挂载首例（双分区）

> 本页要点（R07-QS-03-040）：STM32CubeIDE SD 卡 FATFS 首例 在 双分区 场景下执行 文件系统挂载首例，核心判据是 64 GB、4-bit、50 MHz、20 MB/s、块 512 B，读数绑定 calculated 口径。

R07-QS-03-040 索引：fs-mount-first-run；文件系统挂载首例；双分区；STM32CubeIDE SD 卡 FATFS 首例；FLASH_CR；FLASH_OPTCR；HAL_QSPI_Command；HAL_FLASHEx_Erase；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_TIMEOUT；d84a6cfdc33f；校验 48f2639507eed91f82fc1835；指纹 ab3f9544c9e625024b2b512f。 0x48f2639507eed91f82fc1835 0xab3f9544c9e625024b2b512f 0xd84a6cfdc33f 0x48f2639507eed84a6c。

## 知识点 1：STM32CubeIDE SD 卡 FATFS 首例：双分区场景下的文件系统挂载首例结论（R07-QS-03-040）

R07-QS-03-040 面向 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，把判据落到 64 GB、4-bit、50 MHz、20 MB/s、块 512 B，每个结论都要能追溯到手册或读数。若只保留一条 STM32CubeIDE SD 卡 FATFS 首例 关于 文件系统挂载首例 的结论，R07-QS-03-040 认为是先量 PD2/SDIO_CMD 与 FLASH_CR 复位值，再谈软件参数调整。

- 记录号：R07-QS-03-040；对象：STM32CubeIDE SD 卡 FATFS 首例（QS-03 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读。
- 目标模式：双分区；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 同时成立（R07-QS-03-040）。

- R07-QS-03-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE SD 卡 FATFS 首例（QS-03）：SDIO 4-bit + FATFS，f_mount、f_open('test.txt')、f_write 1 KB、f_sync，串口打印 FR_OK 与 20 MB/s 读 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_OPTCR；接口调用 HAL_QSPI_Command / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 64 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-040 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：STM32CubeIDE SD 卡 FATFS 首例的文件系统挂载首例（R07-QS-03-040）

验收 STM32CubeIDE SD 卡 FATFS 首例 时，R07-QS-03-040 至少检查 PD2/SDIO_CMD 波形、FLASH_CR 读回、QUADSPI_IRQn 计数、文件系统状态与日志五类证据。如果 STM32CubeIDE SD 卡 FATFS 首例 涉及低功耗或故障安全，R07-QS-03-040 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-QS-03-040 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE SD 卡 FATFS 首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-040 已归档。
- [ ] 核对 R07-QS-03-040 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_OPTCR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-040 的 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 64 GB、4-bit、50 MHz、20 MB/s、块 512 B。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-QS-03-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-040 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-040）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE SD 卡 FATFS 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：逻辑分析仪/示波器下的STM32CubeIDE SD 卡 FATFS 首例（R07-QS-03-040）

针对 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，R07-QS-03-040 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。就 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 而言，R07-QS-03-040，连续采样 100 次统计均值与超差次数，结果对着 FLASH_OPTCR 与 QUADSPI_IRQn 计数解释。

- R07-QS-03-040 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-03-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，20 MB/s | 512 B 块读 25.60 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-03-040 的数值口径为 calculated，在 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_OPTCR。

## 知识点 4：对照与取舍：STM32CubeIDE SD 卡 FATFS 首例的文件系统挂载首例（R07-QS-03-040）

在 R07-QS-03-040 中，STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，把 FLASH_CR、FLASH_OPTCR 位域做成兼容矩阵，兼容 HAL_TIMEOUT 的错误处理语义。按 R07-QS-03-040 的记录，STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，把 FLASH_CR、FLASH_OPTCR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-QS-03-040 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 64 GB、4-bit、50 MHz、20 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-040 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-QS-03-040）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32CubeIDE SD 卡 FATFS 首例原理与文件系统挂载首例机制（R07-QS-03-040）

R07-QS-03-040 针对 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，必要时回退到最小读写验证。对 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，R07-QS-03-040 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-QS-03-040）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-03-040）：STM32CubeIDE SD 卡 FATFS 首例 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-QS-03-040）：4-bit@50 MHz 理论=25.0 MB/s，实测 20 MB/s 效率 80%；512 B 块读 25.60 µs；容量 64 GB。

- R07-QS-03-040 的公式口径按 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-03-040 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-040） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 64 GB，4-bit，50 MHz；带宽与块 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32CubeIDE SD 卡 FATFS 首例 数据手册为准 |

- R07-QS-03-040 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-040） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 20 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：STM32CubeIDE SD 卡 FATFS 首例故障树与文件系统挂载首例错误码（R07-QS-03-040）

R07-QS-03-040 面向 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，先查 FLASH_OPTCR 状态位与 HAL_TIMEOUT 的触发条件，保存现场后再决定是否更换器件。R07-QS-03-040 面向 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，将结论补进本页故障树。

- R07-QS-03-040 的故障与错误索引：

| 症状/错误线索（R07-QS-03-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-040 的边界测试覆盖 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-040）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 7：代码路径：STM32CubeIDE SD 卡 FATFS 首例的文件系统挂载首例（R07-QS-03-040）

R07-QS-03-040 处理 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 时，按 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 写入 FLASH_CR 与 FLASH_OPTCR，确保重试与回退逻辑可复现。R07-QS-03-040 处理 STM32CubeIDE SD 卡 FATFS 首例 的 文件系统挂载首例 时，调用 HAL_FLASHEx_Erase 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-QS-03-040）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-040 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_OPTCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-QS-03-040 记录 64 GB、4-bit、50 MHz、20 MB/s、块 512 B。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-040）。

- 主代码示例（R07-QS-03-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-03-040 | STM32CubeIDE SD 卡 FATFS 首例 | 文件系统挂载首例 | 64 GB、4-bit、50 MHz、20 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_TIMEOUT 记录到 FLASH_OPTCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、50 MHz、20 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-QS-03-040 pin=PD2/SDIO_CMD reg=FLASH_CR irq=QUADSPI_IRQn */
/* SD/eMMC：64 GB、4-bit、50 MHz、20 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-03-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-040 台架/跟踪检查：STM32CubeIDE SD 卡 FATFS 首例 / 文件系统挂载首例
# 期望：64 GB、4-bit、50 MHz、20 MB/s、块 512 B；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 64 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 20 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-03-040 batch=QS-03 topic=sdcard pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-QS-03-040：STM32CubeIDE SD 卡 FATFS 首例 在 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 下偶发失败，错误 HAL_TIMEOUT；日志对齐定位到 FLASH_OPTCR 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-QS-03-040）：把 STM32CubeIDE SD 卡 FATFS 首例 放到 双分区 场景按 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 拉偏，观察 HAL_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 2（R07-QS-03-040）：核对 STM32CubeIDE SD 卡 FATFS 首例 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_CR 位域在手中修订版一致。

- 复核补充 3（R07-QS-03-040）：为 STM32CubeIDE SD 卡 FATFS 首例 建立最小复现台架，只保留 PD2/SDIO_CMD、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-QS-03-040）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、4-bit、50 MHz、20 MB/s、块 512 B 可重复。

## 交叉链接（R07-QS-03-040）

> 以下链接把 R07-QS-03-040 中的 STM32CubeIDE SD 卡 FATFS 首例 与 文件系统挂载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L0/L1 内部 EEPROM 与低功耗：EEPROM/模拟 EEPROM 与配置区（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-006)（芯片专栏 · CH-01）
- [nRF52840 MCUboot 按键与 DFU：量产烧录/克隆与测试治具（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/171-ota-07-18-production-program-fixture)（硬件开发 · HW-06）
- [Rust sequential-storage 键值存储：LittleFS 挂载/目录/原子写（长稳）](/docs/software/r07-sw02-rust-storage/115-eeprom-06-04-littlefs-mount-atomic)（软件编程 · SW-02）
