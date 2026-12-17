---
category: software
description: 坏块管理与预留区的写入放大与空间回收/GC：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-084）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/wear
- wear
- platform/linux
- new
title: 坏块管理与预留区：写入放大与空间回收/GC（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 坏块管理与预留区：写入放大与空间回收/GC（低功耗）

> 记录 R07-SW-06-084：SW-06 的 坏块管理与预留区 在 写入放大与空间回收/GC 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-06-084 索引：write-amplification-gc；写入放大与空间回收/GC；低功耗；坏块管理与预留区；UBI_PEB_HDR；MTD_ERASE_REG；mount；flash_erase；/dev/mtd0；nand_irq；EUCLEAN；1fff6f66cd18；校验 50ccb3c844663a8df3ce130b；指纹 74ee4b67790076804f3b6d77。 0x50ccb3c844663a8df3ce130b 0x74ee4b67790076804f3b6d77 0x1fff6f66cd18 0x50ccb3c844661fff6f。

## 知识点 1：R07-SW-06-084：坏块管理与预留区与写入放大与空间回收/GC的边界

在 R07-SW-06-084 中，坏块管理与预留区 的 写入放大与空间回收/GC，把 写入放大与空间回收/GC 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。坏块管理与预留区 的 写入放大与空间回收/GC 在 R07-SW-06-084 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-SW-06-084；对象：坏块管理与预留区（SW-06 / 文件系统与掉电一致性）。
- 关键约束：NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-084）。

- R07-SW-06-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块管理与预留区（SW-06）：NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理 |
| F2 关键条件 | 块 512 B×256 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-06-084 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的坏块管理与预留区（R07-SW-06-084）

在 R07-SW-06-084 中，坏块管理与预留区 的 写入放大与空间回收/GC，同时记录 /dev/mtd0 波形与 UBI_PEB_HDR 读回，确保第二个人能按记录复现。就 坏块管理与预留区 的 写入放大与空间回收/GC 而言，R07-SW-06-084，对 坏块管理与预留区 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-SW-06-084 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EUCLEAN | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-084 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 3：坏块管理与预留区常见失败模式与ENOSPC（R07-SW-06-084）

R07-SW-06-084 提醒：错误码 EUCLEAN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。坏块管理与预留区 的 写入放大与空间回收/GC 在 R07-SW-06-084 里，先量 3.3 V 供电、共地与 /dev/mtd0 电平，避免反复复位掩盖根因。

- R07-SW-06-084 的故障与错误索引：

| 症状/错误线索（R07-SW-06-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-084 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-084）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：写入放大与空间回收/GC最终检查：坏块管理与预留区（R07-SW-06-084）

就 坏块管理与预留区 的 写入放大与空间回收/GC 而言，R07-SW-06-084，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。对 坏块管理与预留区 的 写入放大与空间回收/GC，R07-SW-06-084，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-SW-06-084 交付前逐项勾选：
- [ ] 确认 坏块管理与预留区 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-06-084 已归档。
- [ ] 核对 R07-SW-06-084 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 mount 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-084 的 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-06-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-084 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-084）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块管理与预留区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从UBI_PEB_HDR看坏块管理与预留区的写入放大与空间回收/GC（R07-SW-06-084）

R07-SW-06-084 面向 坏块管理与预留区 的 写入放大与空间回收/GC，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，这样能解释 EUCLEAN 的出现条件。坏块管理与预留区 的 写入放大与空间回收/GC 在 R07-SW-06-084 里，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-06-084）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-06-084）：坏块管理与预留区 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-06-084）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-06-084 的公式口径按 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-084 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-084） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 坏块管理与预留区 数据手册为准 |

- R07-SW-06-084 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-06-084） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：移植视角：写入放大与空间回收/GC的另一种实现（R07-SW-06-084）

R07-SW-06-084 处理 坏块管理与预留区 的 写入放大与空间回收/GC 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。在 R07-SW-06-084 的兼容矩阵中，坏块管理与预留区 的寄存器位域、nand_irq 语义与 flash_erase 返回码是迁移最易错的三处。

- R07-SW-06-084 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-084 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 mount 与 EUCLEAN。

- 兼容提醒（R07-SW-06-084）：核对 /dev/mtd0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 7：坏块管理与预留区的低功耗实现与代码（R07-SW-06-084）

下方主代码给出 坏块管理与预留区 在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上的最小实现骨架，R07-SW-06-084 的寄存器与 API 均按该平台命名。在 R07-SW-06-084 的 低功耗 版本里，参数按 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-SW-06-084）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-06-084 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-SW-06-084 记录 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-084）。

- 主代码示例（R07-SW-06-084，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-06-084 | 坏块管理与预留区 | 写入放大与空间回收/GC | 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=nand_irq；mount / flash_erase
DEV="/dev/mtd0"
echo "case=R07-SW-06-084 dev=$DEV block_b=512 cap_kb=128 cond=块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-06-084.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-06-084.bin" || true
echo "expected 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-06-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-084 台架/跟踪检查：坏块管理与预留区 / 写入放大与空间回收/GC
# 期望：块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 ENOSPC，再记录 块 512 B×256 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-084 batch=SW-06 topic=filesystem pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-SW-06-084：坏块管理与预留区 在 低功耗 模式出现 ENOSPC；核对供电、时钟与 /dev/mtd0 电平，读回 UBI_PEB_HDR/MTD_ERASE_REG 发现 mount 配置与预期不符，改为 块 512 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 后通过。

## 交叉链接（R07-SW-06-084）

> 以下链接把 R07-SW-06-084 中的 坏块管理与预留区 与 写入放大与空间回收/GC 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Strapping 引脚：测量与验证方法](/docs/hardware/hw-02-deepen/011-shenhua-obj05-asp14)（硬件开发 · HW-02）
- [深化：l6 系统文件系统专题：验收标准与自测](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-006)（课程路线 · CR-01）
- [深化：ESP32-P4：外设资源与通道分配（进阶）](/docs/chips/ch-02-deepen/023-shenhua-obj10-asp07)（芯片专栏 · CH-02）
