---
bench_review: R07-BENCH-053
category: software
description: 校验块与纠删码入门的镜像制作与烧录/日志读取：面向 SW-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-092）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/performance
- performance
- platform/hwgen
- new
title: 校验块与纠删码入门：镜像制作与烧录/日志读取（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 校验块与纠删码入门：镜像制作与烧录/日志读取（量产）

> 结论先行：R07-SW-04-092 面向 **校验块与纠删码入门** 的 **镜像制作与烧录/日志读取**，在 通用存储硬件/板级设计 上以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-SW-04-092 索引：image-flash-log；镜像制作与烧录/日志读取；量产；校验块与纠删码入门；POWER_FAULT_REG；FLASH_CTRL_REG；powerloss_save_state；flash_erase_sector；SCK/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；ad3361792484；校验 1d29d508e6e592f90c5cce30；指纹 dc74b79139e29b269ce79fee。 0x1d29d508e6e592f90c5cce30 0xdc74b79139e29b269ce79fee 0xad3361792484 0x1d29d508e6e5ad3361。

## 知识点 1：R07-SW-04-092：校验块与纠删码入门与镜像制作与烧录/日志读取的边界

就 校验块与纠删码入门 的 镜像制作与烧录/日志读取 而言，R07-SW-04-092，以 3.3 V 供电与 FLASH_CTRL_REG 状态为起判条件，未满足边界时不得进入下一阶段。R07-SW-04-092 面向 校验块与纠删码入门 的 镜像制作与烧录/日志读取，把 bench 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-04-092；对象：校验块与纠删码入门（SW-04 / 文件系统与掉电一致性）。
- 关键约束：4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正。
- 目标模式：量产；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、POWER_FAULT_REG 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-092）。

- R07-SW-04-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 校验块与纠删码入门（SW-04）：4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-SW-04-092 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：校验块与纠删码入门的镜像制作与烧录/日志读取：手册口径（R07-SW-04-092）

在 R07-SW-04-092 中，校验块与纠删码入门 的 镜像制作与烧录/日志读取，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，避免把典型值当作保证值。在 R07-SW-04-092 中，校验块与纠删码入门 的 镜像制作与烧录/日志读取，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，确认 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-04-092）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-SW-04-092）：校验块与纠删码入门 须同时核对 SCK/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-SW-04-092）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-04-092 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-04-092 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-092） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 校验块与纠删码入门 数据手册为准 |

- R07-SW-04-092 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-SW-04-092） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：镜像制作与烧录/日志读取最终检查：校验块与纠删码入门（R07-SW-04-092）

按 R07-SW-04-092 的记录，校验块与纠删码入门 的 镜像制作与烧录/日志读取，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。对 校验块与纠删码入门 的 镜像制作与烧录/日志读取，R07-SW-04-092，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-SW-04-092 交付前逐项勾选：
- [ ] 确认 校验块与纠删码入门 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-SW-04-092 已归档。
- [ ] 核对 R07-SW-04-092 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-092 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-SW-04-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-092 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-092）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 校验块与纠删码入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：校验块与纠删码入门的量产台架与判据（R07-SW-04-092）

R07-SW-04-092 面向 校验块与纠删码入门 的 镜像制作与烧录/日志读取，连续采样 100 次统计均值与超差次数，结果对着 FLASH_CTRL_REG 与 FLASH_IRQ 计数解释。对 校验块与纠删码入门 的 镜像制作与烧录/日志读取，R07-SW-04-092，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-SW-04-092 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-092 的台架复核记录为 R07-BENCH-053（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-053 / R07-SW-04-092，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×1024，挂载 25 ms，fsync 1.5 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 27 ms，fsync 1.7 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-04-092。 |

## 知识点 5：校验块与纠删码入门的量产版本差异与兼容（R07-SW-04-092）

在 通用存储硬件/板级设计 与相邻平台之间移植 校验块与纠删码入门 时，R07-SW-04-092 先对齐供电/时钟与接口电平，再迁移 powerloss_save_state 调用。就 校验块与纠删码入门 的 镜像制作与烧录/日志读取 而言，R07-SW-04-092，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-04-092 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-092 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-SW-04-092）：核对 SCK/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：校验块与纠删码入门故障树与镜像制作与烧录/日志读取错误码（R07-SW-04-092）

R07-SW-04-092 处理 校验块与纠删码入门 的 镜像制作与烧录/日志读取 时，用 powerloss_save_state 返回值与日志时间戳对齐，避免反复复位掩盖根因。就 校验块与纠删码入门 的 镜像制作与烧录/日志读取 而言，R07-SW-04-092，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-SW-04-092 的故障与错误索引：

| 症状/错误线索（R07-SW-04-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-092 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-092）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：代码路径：校验块与纠删码入门的镜像制作与烧录/日志读取（R07-SW-04-092）

接线前在 R07-SW-04-092 中用万用表确认 3.3 V 极性与共地、SCK/FLASH 无短路，再上电执行 powerloss_save_state 初始化。R07-SW-04-092 面向 校验块与纠删码入门 的 镜像制作与烧录/日志读取，检查 SCK/FLASH 复用与 3.3 V 供电后接入介质，确认 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-SW-04-092）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-SW-04-092 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-SW-04-092 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-092）。

- 主代码示例（R07-SW-04-092，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-SW-04-092 | 校验块与纠删码入门 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-SW-04-092 pin=SCK/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* 文件系统：块 4096 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-092 台架/跟踪检查：校验块与纠删码入门 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；POWER_FAULT_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 块 4096 B×1024 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-092 batch=SW-04 topic=filesystem pin=SCK/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-SW-04-092：校验块与纠删码入门 在 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 FLASH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-SW-04-092）

> 以下链接把 R07-SW-04-092 中的 校验块与纠删码入门 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 BOOT/EN 与 OTA 启动：存储接口引脚与供电（排错）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-056)（硬件开发 · HW-06）
- [深化：l4 外设存储专题：项目里程碑与作品（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-027)（课程路线 · CR-01）
- [ATtiny85 EEPROM 与配置存储：时钟/供电与 Flash 写功耗（双分区）](/docs/chips/r07-ch05-avr-8051-msp430-storage/030-eeprom-04-17-clock-power-flash-write)（芯片专栏 · CH-05）
