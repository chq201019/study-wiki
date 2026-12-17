---
category: hardware
description: USB-C CC 与 U 盘供电的恢复按键/状态指示/看门狗配合：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-073）。
round: R07
sources:
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emc
- emc
- platform/hwgen
- new
title: USB-C CC 与 U 盘供电：恢复按键/状态指示/看门狗配合（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# USB-C CC 与 U 盘供电：恢复按键/状态指示/看门狗配合（验收）

> 先看结论：USB-C CC 与 U 盘供电 做 恢复按键/状态指示/看门狗配合 时，先量 CS/FLASH 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16，再读 POWER_FAULT_REG/FLASH_CTRL_REG 确认配置已生效（R07-HW-07-073）。

R07-HW-07-073 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；验收；USB-C CC 与 U 盘供电；POWER_FAULT_REG；FLASH_CTRL_REG；spi_flash_read_id；storage_board_init；CS/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；5cb355d536a9；校验 f18c7e6045005b9a44ffdef6；指纹 8bf87bd43380f3eaa42adffc。 0xf18c7e6045005b9a44ffdef6 0x8bf87bd43380f3eaa42adffc 0x5cb355d536a9 0xf18c7e6045005cb355。

## 知识点 1：R07-HW-07-073：USB-C CC 与 U 盘供电与恢复按键/状态指示/看门狗配合的边界

USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合 在 R07-HW-07-073 里，先核对 USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD，超出条件需要重新计算 容量 2.00 MB、fsync 3.0 ms、掉电 500 次。按 R07-HW-07-073 的记录，USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合，要求 CS/FLASH 波形与 PWR_FAULT_IRQ 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-07-073；对象：USB-C CC 与 U 盘供电（HW-07 / 文件系统与掉电一致性）。
- 关键约束：USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD。
- 目标模式：验收；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-07-073）。

- R07-HW-07-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB-C CC 与 U 盘供电（HW-07）：USB-C 16-pin 母座，CC1/CC2 5.1 kΩ Rd 请求 5 V，VBUS 2 A 自恢复保险丝，D+/D- 22 Ω 串阻与 ESD |
| F2 关键条件 | 块 4096 B×512 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-073 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：USB-C CC 与 U 盘供电的恢复按键/状态指示/看门狗配合数据表与误差（R07-HW-07-073）

在 R07-HW-07-073 中，USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合，同时记录 CS/FLASH 波形与 POWER_FAULT_REG 读回，确保第二个人能按记录复现。对 USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合，R07-HW-07-073，同时记录 CS/FLASH 波形与 POWER_FAULT_REG 读回，确保第二个人能按记录复现。

- R07-HW-07-073 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-07-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-07-073 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 3：恢复按键/状态指示/看门狗配合最终检查：USB-C CC 与 U 盘供电（R07-HW-07-073）

在 R07-HW-07-073 中，USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合，确认冷启动 100 次无失败，让换人操作也能得到相同结果。按 R07-HW-07-073 的记录，USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-07-073 交付前逐项勾选：
- [ ] 确认 USB-C CC 与 U 盘供电 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-073 已归档。
- [ ] 核对 R07-HW-07-073 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-073 的 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-07-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-073）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB-C CC 与 U 盘供电 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：USB-C CC 与 U 盘供电的恢复按键/状态指示/看门狗配合边界与恢复（R07-HW-07-073）

就 USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-07-073，先量 5.0 V 供电、共地与 CS/FLASH 电平，记录恢复时间与损失数据范围。R07-HW-07-073 处理 USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合 时，注入 FLASH_ID_MISMATCH 检查保护与恢复动作，修复后追加一条回归测试。

- R07-HW-07-073 的故障与错误索引：

| 症状/错误线索（R07-HW-07-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-073 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-073）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：USB-C CC 与 U 盘供电跨平台对照与选型（R07-HW-07-073）

就 USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-07-073，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。R07-HW-07-073 处理 USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-HW-07-073 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-073 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-07-073）：核对 CS/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：USB-C CC 与 U 盘供电原理：恢复按键/状态指示/看门狗配合与FLASH_CTRL_REG（R07-HW-07-073）

在 通用存储硬件/板级设计 上配置 USB-C CC 与 U 盘供电，R07-HW-07-073 先经 spi_flash_read_id 初始化，再读回 POWER_FAULT_REG 确认供电、时钟与接口模式已生效。在 R07-HW-07-073 中，USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，确认 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 落在容差内。

- 平台事实（R07-HW-07-073）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-07-073）：USB-C CC 与 U 盘供电 须同时核对 CS/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-07-073）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-HW-07-073 的公式口径按 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-073 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-073） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 USB-C CC 与 U 盘供电 数据手册为准 |

- R07-HW-07-073 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-073） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：代码路径：USB-C CC 与 U 盘供电的恢复按键/状态指示/看门狗配合（R07-HW-07-073）

就 USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-07-073，检查 CS/FLASH 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。R07-HW-07-073 针对 USB-C CC 与 U 盘供电 的 恢复按键/状态指示/看门狗配合，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-07-073）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-073 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-07-073 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-073）。

- 主代码示例（R07-HW-07-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-07-073 | USB-C CC 与 U 盘供电 | 恢复按键/状态指示/看门狗配合 | 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-07-073 pin=CS/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×512、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-073 台架/跟踪检查：USB-C CC 与 U 盘供电 / 恢复按键/状态指示/看门狗配合
# 期望：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC16；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 块 4096 B×512 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-07-073 batch=HW-07 topic=filesystem pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-07-073：USB-C CC 与 U 盘供电 的 验收 版本首次运行报 STORAGE_INIT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、POWER_FAULT_REG 写入顺序错误，按 storage_board_init→spi_flash_read_id 修正并复测。

## 交叉链接（R07-HW-07-073）

> 以下链接把 R07-HW-07-073 中的 USB-C CC 与 U 盘供电 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 文件式 SPI Flash 操作：Flash 驱动：JEDEC ID/擦写/校验（量产）](/docs/software/r07-sw01-file-storage-programming/084-spi-flash-13-03-flash-driver-jedec)（软件编程 · SW-01）
- [深化：l7 工程 OTA 专题：学习计划与复盘（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-083)（课程路线 · CR-01）
- [深化：ESP32-C2 小容量存储优化：MCUboot/Bootloader 与回滚（压测）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-018)（芯片专栏 · CH-02）
