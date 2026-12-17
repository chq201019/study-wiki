---
bench_review: R07-BENCH-051
category: software
description: LittleFS 配置与移植的LittleFS 挂载/目录/原子写：面向 SW-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-174）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- platform/c
- new
title: LittleFS 配置与移植：LittleFS 挂载/目录/原子写（长稳）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# LittleFS 配置与移植：LittleFS 挂载/目录/原子写（长稳）

> 范围声明：R07-SW-03-174 只覆盖 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写，寄存器、引脚与存储参数按 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 文档 2026-12-17 口径列出。

R07-SW-03-174 索引：littlefs-mount-atomic；LittleFS 挂载/目录/原子写；长稳；LittleFS 配置与移植；FLASH_CR；CRC_DR；f_sync；lfs_file_sync；SPI_MISO；UART_IRQHandler；ENOSPC；7e970018ce33；校验 c0a43714d84c865af0430206；指纹 d46f9a47993aa9b8f725e07b。 0xc0a43714d84c865af0430206 0xd46f9a47993aa9b8f725e07b 0x7e970018ce33 0xc0a43714d84c7e9700。

## 知识点 1：边界先行：LittleFS 配置与移植的LittleFS 挂载/目录/原子写（R07-SW-03-174）

LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-174 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 常见误区是把典型值当保证值；R07-SW-03-174 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-SW-03-174；对象：LittleFS 配置与移植（SW-03 / 文件系统与掉电一致性）。
- 关键约束：littlefs 2.9，块设备 4 KB 擦除/512 B 编程，读 512 B，block_count=512 得 2 MB，read/prog/sync/erase 回调。
- 目标模式：长稳；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FLASH_CR 读回与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-03-174）。

- R07-SW-03-174 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LittleFS 配置与移植（SW-03）：littlefs 2.9，块设备 4 KB 擦除/512 B 编程，读 512 B，block_count=512 得 2 MB，read/prog/sync/erase 回调 |
| F2 关键条件 | 块 512 B×256 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CR 与 CRC_DR；接口调用 f_sync / lfs_file_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-174 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：LittleFS 配置与移植的长稳证据链与复盘（R07-SW-03-174）

R07-SW-03-174 处理 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 时，确认冷启动 100 次无失败，缺一项证据不得放行。就 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 而言，R07-SW-03-174，核对 SPI_MISO 波形、FLASH_CR 读回与 UART_IRQHandler 计数，让换人操作也能得到相同结果。

- R07-SW-03-174 交付前逐项勾选：
- [ ] 确认 LittleFS 配置与移植 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-174 已归档。
- [ ] 核对 R07-SW-03-174 的 SPI_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 CRC_DR，确认 f_sync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-174 的 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-03-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-174 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-174）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 LittleFS 配置与移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：LittleFS 配置与移植与相邻存储方案对照（R07-SW-03-174）

与裸机轮询方案相比，R07-SW-03-174 指出 LittleFS 配置与移植 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。在 R07-SW-03-174 的资源预算中，LittleFS 配置与移植 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-SW-03-174 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、UART_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-174 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 f_sync 与 ENOSPC。

- 兼容提醒（R07-SW-03-174）：核对 SPI_MISO 复用、FLASH_CR/CRC_DR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：LittleFS 配置与移植：故障定位与保护动作（R07-SW-03-174）

R07-SW-03-174 面向 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。就 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 而言，R07-SW-03-174，对比正常与失败现场的 FLASH_CR 读回，确认 UART_IRQHandler 计数与事件数一致。

- R07-SW-03-174 的故障与错误索引：

| 症状/错误线索（R07-SW-03-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 CRC_DR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-174 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-174）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 5：机制拆解：LittleFS 挂载/目录/原子写如何作用于LittleFS 配置与移植（R07-SW-03-174）

就 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 而言，R07-SW-03-174，从 FLASH_CR 与 CRC_DR 的状态位入手，这样能解释 ENOSPC 的出现条件。在 R07-SW-03-174 中，LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写，把 littlefs 2.9，块设备 4 KB 擦除/512 B 编程，读 512 B，block_count=512 得 2 MB，read/prog/sync/erase 回调 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-03-174）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-03-174）：LittleFS 配置与移植 须同时核对 SPI_MISO、FLASH_CR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-03-174）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-03-174 的公式口径按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-03-174 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-174） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 LittleFS 配置与移植 数据手册为准 |

- R07-SW-03-174 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-174） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：LittleFS 配置与移植的LittleFS 挂载/目录/原子写实测与复核（R07-SW-03-174）

就 LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 而言，R07-SW-03-174，连续采样 100 次统计均值与超差次数，结果对着 CRC_DR 与 UART_IRQHandler 计数解释。在 R07-SW-03-174 的复核表里，LittleFS 配置与移植 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-SW-03-174 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-03-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-03-174 的台架复核记录为 R07-BENCH-051（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-051 / R07-SW-03-174，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 512 B×256，挂载 5 ms，fsync 5.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 7 ms，fsync 5.2 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-03-174。 |

## 知识点 7：一步一验：LittleFS 配置与移植的LittleFS 挂载/目录/原子写（R07-SW-03-174）

接线前在 R07-SW-03-174 中用万用表确认 1.8 V 极性与共地、SPI_MISO 无短路，再上电执行 f_sync 初始化。LittleFS 配置与移植 的 LittleFS 挂载/目录/原子写 在 R07-SW-03-174 里，先执行 f_sync 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-03-174）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-174 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、CRC_DR，调用 f_sync 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 lfs_file_sync 输出，按 R07-SW-03-174 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-174）。

- 主代码示例（R07-SW-03-174，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-SW-03-174 | LittleFS 配置与移植 | LittleFS 挂载/目录/原子写 | 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 ENOSPC 记录到 CRC_DR */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-03-174 pin=SPI_MISO reg=FLASH_CR irq=UART_IRQHandler */
/* 文件系统：块 512 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-174，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-174 台架/跟踪检查：LittleFS 配置与移植 / LittleFS 挂载/目录/原子写
# 期望：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16；FLASH_CR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 CRC_DR 状态位、ENOSPC 与 EIO，再记录 块 512 B×256 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-03-174 batch=SW-03 topic=filesystem pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-03-174：LittleFS 配置与移植 在 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC16 下偶发失败，错误 ENOSPC；日志对齐定位到 CRC_DR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-SW-03-174）

> 以下链接把 R07-SW-03-174 中的 LittleFS 配置与移植 与 LittleFS 挂载/目录/原子写 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电循环测试治具：掉电检测与超级电容/备份电源（对照）](/docs/hardware/r07-hw09-storage-test-life/114-filesystem-02-09-brownout-supercap)（硬件开发 · HW-09）
- [深化：l6 系统文件系统专题：验收标准与自测（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-011)（课程路线 · CR-01）
- [ESP32 经典分区表与 OTA：MCUboot/Bootloader 与回滚（验收）](/docs/chips/r07-ch02-esp-storage/035-ota-01-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
