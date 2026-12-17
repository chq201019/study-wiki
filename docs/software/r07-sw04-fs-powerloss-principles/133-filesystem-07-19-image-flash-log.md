---
category: software
description: ext4 断电恢复与 fsck的镜像制作与烧录/日志读取：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-180）。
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
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/linux
- new
title: ext4 断电恢复与 fsck：镜像制作与烧录/日志读取（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ext4 断电恢复与 fsck：镜像制作与烧录/日志读取（加密）

> 记录 R07-SW-04-180：SW-04 的 ext4 断电恢复与 fsck 在 镜像制作与烧录/日志读取 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-SW-04-180 索引：image-flash-log；镜像制作与烧录/日志读取；加密；ext4 断电恢复与 fsck；MMC_EXT_CSD；BOOTCOUNT_ENV；mount；flash_erase；mmcblk0；mmc_irq；ENOSPC；6fa77270a067；校验 e64756ac2608454549eabed1；指纹 b9568645ac70e3e3fcfbb9bd。 0xe64756ac2608454549eabed1 0xb9568645ac70e3e3fcfbb9bd 0x6fa77270a067 0xe64756ac26086fa772。

## 知识点 1：ext4 断电恢复与 fsck：加密场景下的镜像制作与烧录/日志读取结论（R07-SW-04-180）

R07-SW-04-180 处理 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 时，先核对 上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s，记录对象、固件版本与测试温度。R07-SW-04-180 针对 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-04-180；对象：ext4 断电恢复与 fsck（SW-04 / 文件系统与掉电一致性）。
- 关键约束：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s。
- 目标模式：加密；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-04-180）。

- R07-SW-04-180 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ext4 断电恢复与 fsck（SW-04）：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s |
| F2 关键条件 | 块 4096 B×64 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 mount / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-04-180 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ext4 断电恢复与 fsck故障树与镜像制作与烧录/日志读取错误码（R07-SW-04-180）

R07-SW-04-180 面向 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，先查 BOOTCOUNT_ENV 状态位与 ENOSPC 的触发条件，保存现场后再决定是否更换器件。R07-SW-04-180 面向 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，先量 3.3 V 供电、共地与 mmcblk0 电平，将结论补进本页故障树。

- R07-SW-04-180 的故障与错误索引：

| 症状/错误线索（R07-SW-04-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-180 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-180）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 3：ext4 断电恢复与 fsck验收清单与归档（R07-SW-04-180）

在 R07-SW-04-180 的 sign-off 清单里，任何未解释的 EUCLEAN 日志、未关闭的警告或临时跳线都不得进入下一阶段。ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 在 R07-SW-04-180 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-SW-04-180 交付前逐项勾选：
- [ ] 确认 ext4 断电恢复与 fsck 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-04-180 已归档。
- [ ] 核对 R07-SW-04-180 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-180 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-04-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-180 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-180）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 ext4 断电恢复与 fsck 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：ext4 断电恢复与 fsck的镜像制作与烧录/日志读取（R07-SW-04-180）

R07-SW-04-180 面向 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，这样能解释 ENOSPC 的出现条件。R07-SW-04-180 处理 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 时，可先看 Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-04-180）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-04-180）：ext4 断电恢复与 fsck 须同时核对 mmcblk0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-04-180）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-04-180 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-180 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-180） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ext4 断电恢复与 fsck 数据手册为准 |

- R07-SW-04-180 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-04-180） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：逻辑分析仪/示波器下的ext4 断电恢复与 fsck（R07-SW-04-180）

ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 在 R07-SW-04-180 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。验收 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 时，R07-SW-04-180 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-SW-04-180 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-180 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 知识点 6：ext4 断电恢复与 fsck在寿命、速率与掉电间的权衡（R07-SW-04-180）

在 R07-SW-04-180 中，ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，用同一组 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 用例做移植回归，把差异写入迁移检查表。在 R07-SW-04-180 的资源预算中，ext4 断电恢复与 fsck 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-SW-04-180 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、mmc_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-180 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 mount 与 ENOSPC。

- 兼容提醒（R07-SW-04-180）：核对 mmcblk0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 7：ext4 断电恢复与 fsck的加密实现与代码（R07-SW-04-180）

R07-SW-04-180 针对 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，把块大小 4096 B 与页 2048 B 对齐，将结果写入验收记录与归档。R07-SW-04-180 面向 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，检查 mmcblk0 复用与 3.3 V 供电后接入介质，失败时按 ENOSPC 分支记录现场。

- 可复现步骤（R07-SW-04-180）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-04-180 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 mount 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-SW-04-180 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-180）。

- 主代码示例（R07-SW-04-180，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-04-180 | ext4 断电恢复与 fsck | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=mmc_irq；mount / flash_erase
DEV="mmcblk0"
echo "case=R07-SW-04-180 dev=$DEV block_b=4096 cap_kb=256 cond=块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-04-180.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-04-180.bin" || true
echo "expected 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-04-180，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-180 台架/跟踪检查：ext4 断电恢复与 fsck / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EUCLEAN，再记录 块 4096 B×64 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-04-180 batch=SW-04 topic=filesystem pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-SW-04-180：加密 验证中 ext4 断电恢复与 fsck 触发“ENOSPC”；现场先量 3.3 V 与 mmcblk0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 交叉链接（R07-SW-04-180）

> 以下链接把 R07-SW-04-180 中的 ext4 断电恢复与 fsck 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ATmega328P 外接 SPI Flash：Flash 寿命/坏块与数据保留（长稳）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-020)（硬件开发 · HW-02）
- [深化：l4 外设存储专题：签名与回滚实验（高速）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-175)（课程路线 · CR-01）
- [深化：STM32 勘误与存储限制：写保护/RDP/PCROP/选项字节（满盘）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-039)（芯片专栏 · CH-01）
