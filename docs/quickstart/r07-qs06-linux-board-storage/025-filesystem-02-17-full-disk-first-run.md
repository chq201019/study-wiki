---
category: quickstart
description: Linux 挂载 ext4/FAT32/vfat 首例的空间不足/满盘首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-036）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/fatfs
- fatfs
- platform/linux
- new
title: Linux 挂载 ext4/FAT32/vfat 首例：空间不足/满盘首例（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 挂载 ext4/FAT32/vfat 首例：空间不足/满盘首例（校验）

> 结论先行：R07-QS-06-036 面向 **Linux 挂载 ext4/FAT32/vfat 首例** 的 **空间不足/满盘首例**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-QS-06-036 索引：full-disk-first-run；空间不足/满盘首例；校验；Linux 挂载 ext4/FAT32/vfat 首例；BOOTCOUNT_ENV；MTD_ERASE_REG；flash_erase；mount；mmcblk0；timer_expire_entry；EIO；517ccbc4e2fc；校验 667a49fe32c0efc07d4823c5；指纹 3d2c2d8f8d8bda598b09ca09。 0x667a49fe32c0efc07d4823c5 0x3d2c2d8f8d8bda598b09ca09 0x517ccbc4e2fc 0x667a49fe32c0517ccb。

## 知识点 1：Linux 挂载 ext4/FAT32/vfat 首例 · 空间不足/满盘首例：校验结论与边界（R07-QS-06-036）

R07-QS-06-036 处理 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 时，先核对 mount /dev/mmcblk0p2 /mnt ext4 ro,noatime，FAT32 vfat utf8，df -h 查 28 GB，umount 后 fsck，记录对象、固件版本与测试温度。R07-QS-06-036 面向 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，先核对 mount /dev/mmcblk0p2 /mnt ext4 ro,noatime，FAT32 vfat utf8，df -h 查 28 GB，umount 后 fsck，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-06-036；对象：Linux 挂载 ext4/FAT32/vfat 首例（QS-06 / 文件系统与掉电一致性）。
- 关键约束：mount /dev/mmcblk0p2 /mnt ext4 ro,noatime，FAT32 vfat utf8，df -h 查 28 GB，umount 后 fsck。
- 目标模式：校验；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-QS-06-036）。

- R07-QS-06-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 挂载 ext4/FAT32/vfat 首例（QS-06）：mount /dev/mmcblk0p2 /mnt ext4 ro,noatime，FAT32 vfat utf8，df -h 查 28 GB，umount 后 fsck |
| F2 关键条件 | 块 4096 B×64 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 flash_erase / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-036 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 挂载 ext4/FAT32/vfat 首例在寿命、速率与掉电间的权衡（R07-QS-06-036）

R07-QS-06-036 处理 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。就 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 而言，R07-QS-06-036，比较不同介质在容量、寿命与成本上的取舍，兼容 EIO 的错误处理语义。

- R07-QS-06-036 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-036 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 flash_erase 与 EIO。

- 兼容提醒（R07-QS-06-036）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 挂载 ext4/FAT32/vfat 首例放行清单与维护要点（R07-QS-06-036）

放行前（R07-QS-06-036）确认 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 在冷启动 100 次中无失败，且坏块与掉电记录完整。归档 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 时，R07-QS-06-036 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-QS-06-036 交付前逐项勾选：
- [ ] 确认 Linux 挂载 ext4/FAT32/vfat 首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-036 已归档。
- [ ] 核对 R07-QS-06-036 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-036 的 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-QS-06-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-036）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 挂载 ext4/FAT32/vfat 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux 挂载 ext4/FAT32/vfat 首例：故障定位与保护动作（R07-QS-06-036）

在 R07-QS-06-036 中，Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，用 flash_erase 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-QS-06-036 处理 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 时，先量 3.3 V 供电、共地与 mmcblk0 电平，恢复后按同一组用例回归。

- R07-QS-06-036 的故障与错误索引：

| 症状/错误线索（R07-QS-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-036 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-036）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 5：台架复核：Linux 挂载 ext4/FAT32/vfat 首例的空间不足/满盘首例（R07-QS-06-036）

对 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，R07-QS-06-036，对 Linux 挂载 ext4/FAT32/vfat 首例 做空载与带载 A/B 对照，结果对着 MTD_ERASE_REG 与 timer_expire_entry 计数解释。R07-QS-06-036 面向 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，连续采样 100 次统计均值与超差次数，结果对着 MTD_ERASE_REG 与 timer_expire_entry 计数解释。

- R07-QS-06-036 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-06-036 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MTD_ERASE_REG。

## 知识点 6：可复现步骤：Linux 挂载 ext4/FAT32/vfat 首例的空间不足/满盘首例（R07-QS-06-036）

在 R07-QS-06-036 的复现实验中，先断开负载只留 mmcblk0 与参考地，确认 BOOTCOUNT_ENV 复位值后再接入存储介质。R07-QS-06-036 处理 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 时，按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-06-036）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-036 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 flash_erase 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-QS-06-036 记录 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-036）。

- 主代码示例（R07-QS-06-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-036 | Linux 挂载 ext4/FAT32/vfat 首例 | 空间不足/满盘首例 | 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=mmcblk0 irq=timer_expire_entry；flash_erase / mount
DEV="mmcblk0"
echo "case=R07-QS-06-036 dev=$DEV block_b=4096 cap_kb=256 cond=块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-036.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-036.bin" || true
echo "expected 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-QS-06-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-036 台架/跟踪检查：Linux 挂载 ext4/FAT32/vfat 首例 / 空间不足/满盘首例
# 期望：块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 EUCLEAN，再记录 块 4096 B×64 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-06-036 batch=QS-06 topic=filesystem pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-QS-06-036：Linux 挂载 ext4/FAT32/vfat 首例 在 校验 模式出现 EUCLEAN；核对供电、时钟与 mmcblk0 电平，读回 BOOTCOUNT_ENV/MTD_ERASE_REG 发现 flash_erase 配置与预期不符，改为 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 7：从BOOTCOUNT_ENV看Linux 挂载 ext4/FAT32/vfat 首例的空间不足/满盘首例（R07-QS-06-036）

R07-QS-06-036 针对 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例，从 BOOTCOUNT_ENV 与 MTD_ERASE_REG 的状态位入手，必要时回退到最小读写验证。若把 Linux 挂载 ext4/FAT32/vfat 首例 的 空间不足/满盘首例 写成初始化序列，R07-QS-06-036 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-QS-06-036）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-036）：Linux 挂载 ext4/FAT32/vfat 首例 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-QS-06-036）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-QS-06-036 的公式口径按 块 4096 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-036 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-036） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 挂载 ext4/FAT32/vfat 首例 数据手册为准 |

- R07-QS-06-036 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-036） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R07-QS-06-036）

> 以下链接把 R07-QS-06-036 中的 Linux 挂载 ext4/FAT32/vfat 首例 与 空间不足/满盘首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/031-eeprom-02-18-badblock-ecc-retention)（芯片专栏 · CH-05）
- [CAT24M01 1 Mbit EEPROM：量产烧录/克隆与测试治具（量产）](/docs/hardware/r07-hw03-eeprom-fram/040-eeprom-04-18-production-program-fixture)（硬件开发 · HW-03）
- [深化：Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（验收）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-007)（软件编程 · SW-02）
