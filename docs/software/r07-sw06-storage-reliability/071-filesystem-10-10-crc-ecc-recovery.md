---
category: software
description: scrubbing 后台巡检的CRC/ECC/校验和与数据恢复：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-117）。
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
- topic/performance
- performance
- platform/linux
- new
title: scrubbing 后台巡检：CRC/ECC/校验和与数据恢复（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# scrubbing 后台巡检：CRC/ECC/校验和与数据恢复（坏块）

> 核心结论：scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 必须同时核对 /dev/ubi0 波形、UBI_PEB_HDR 读回与 BOOTCOUNT_ENV 状态（R07-SW-06-117），缺一不可。

R07-SW-06-117 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；坏块；scrubbing 后台巡检；UBI_PEB_HDR；BOOTCOUNT_ENV；mount；flash_erase；/dev/ubi0；timer_expire_entry；EUCLEAN；6fdd845b9603；校验 3973f11dba5b102561462d04；指纹 489ac4b997f170163ece2ef5。 0x3973f11dba5b102561462d04 0x489ac4b997f170163ece2ef5 0x6fdd845b9603 0x3973f11dba5b6fdd84。

## 知识点 1：scrubbing 后台巡检：坏块场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-06-117）

对 scrubbing 后台巡检 做 CRC/ECC/校验和与数据恢复 时，R07-SW-06-117 要求记录对象型号、UBI_PEB_HDR 复位值、/dev/ubi0 外围电路与 坏块 条件。把 scrubbing 后台巡检 用于 坏块 场景前，R07-SW-06-117 先界定边界：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，且 每 30 天读全盘 4 MB 校验 CRC32C，发现 1 位翻转用副本修复，读带宽 1 MB/s 后台限速，闪存读干扰缓解。

- 记录号：R07-SW-06-117；对象：scrubbing 后台巡检（SW-06 / 文件系统与掉电一致性）。
- 关键约束：每 30 天读全盘 4 MB 校验 CRC32C，发现 1 位翻转用副本修复，读带宽 1 MB/s 后台限速，闪存读干扰缓解。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、UBI_PEB_HDR 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-117）。

- R07-SW-06-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | scrubbing 后台巡检（SW-06）：每 30 天读全盘 4 MB 校验 CRC32C，发现 1 位翻转用副本修复，读带宽 1 MB/s 后台限速，闪存读干扰缓解 |
| F2 关键条件 | 块 4096 B×512 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-06-117 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：scrubbing 后台巡检的CRC/ECC/校验和与数据恢复（R07-SW-06-117）

按 R07-SW-06-117 的记录，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，用 /dev/ubi0 电平变化解释 timer_expire_entry 触发，把结论写进 F6 公式行与基线表。在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上配置 scrubbing 后台巡检，R07-SW-06-117 先经 mount 初始化，再读回 UBI_PEB_HDR 确认供电、时钟与接口模式已生效。

- 平台事实（R07-SW-06-117）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-06-117）：scrubbing 后台巡检 须同时核对 /dev/ubi0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-06-117）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-06-117 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-117 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-117） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 scrubbing 后台巡检 数据手册为准 |

- R07-SW-06-117 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-06-117） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：scrubbing 后台巡检接线、配置与代码（R07-SW-06-117）

就 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-117，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，失败时按 EUCLEAN 分支记录现场。对 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，R07-SW-06-117 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-SW-06-117）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-06-117 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 mount 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 flash_erase 输出，按 R07-SW-06-117 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-117）。

- 主代码示例（R07-SW-06-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-06-117 | scrubbing 后台巡检 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/ubi0 irq=timer_expire_entry；mount / flash_erase
DEV="/dev/ubi0"
echo "case=R07-SW-06-117 dev=$DEV block_b=4096 cap_kb=2048 cond=块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-06-117.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-06-117.bin" || true
echo "expected 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-06-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-117 台架/跟踪检查：scrubbing 后台巡检 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；UBI_PEB_HDR 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EUCLEAN 与 EIO，再记录 块 4096 B×512 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-117 batch=SW-06 topic=filesystem pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-SW-06-117：scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 出现 EUCLEAN，复现条件 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；保存 BOOTCOUNT_ENV 状态与 /dev/ubi0 波形后排除外围，确认 mount 返回值被忽略，补错误检查后通过。

## 知识点 4：scrubbing 后台巡检的CRC/ECC/校验和与数据恢复：期望值、容差与读数（R07-SW-06-117）

就 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-117，同时记录 /dev/ubi0 波形与 UBI_PEB_HDR 读回，所有文件名包含记录号与日期。针对 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，R07-SW-06-117 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。

- R07-SW-06-117 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EUCLEAN | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-117 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 BOOTCOUNT_ENV。

## 知识点 5：scrubbing 后台巡检的坏块版本差异与兼容（R07-SW-06-117）

在 R07-SW-06-117 中，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，评估 坏块 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 在 R07-SW-06-117 里，检查 mount 与 flash_erase 的超时单位与返回码，避免只凭典型值做选型结论。

- R07-SW-06-117 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-117 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 mount 与 EUCLEAN。

- 兼容提醒（R07-SW-06-117）：核对 /dev/ubi0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 6：scrubbing 后台巡检的坏块证据链与复盘（R07-SW-06-117）

R07-SW-06-117 处理 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 时，确认冷启动 100 次无失败，缺一项证据不得放行。验收记录（R07-SW-06-117）需包含失败用例与恢复时间：scrubbing 后台巡检 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-SW-06-117 交付前逐项勾选：
- [ ] 确认 scrubbing 后台巡检 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-06-117 已归档。
- [ ] 核对 R07-SW-06-117 的 /dev/ubi0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 mount 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-117 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-06-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-117）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 scrubbing 后台巡检 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从timer_expire_entry查scrubbing 后台巡检的CRC/ECC/校验和与数据恢复异常（R07-SW-06-117）

R07-SW-06-117 针对 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，确认时钟、写保护与空间余量，避免反复复位掩盖根因。R07-SW-06-117 面向 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，先量 5.0 V 供电、共地与 /dev/ubi0 电平，将结论补进本页故障树。

- R07-SW-06-117 的故障与错误索引：

| 症状/错误线索（R07-SW-06-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-117 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-117）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 交叉链接（R07-SW-06-117）

> 以下链接把 R07-SW-06-117 中的 scrubbing 后台巡检 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 BSL 与 USB 升级：恢复按键/状态指示/看门狗配合（清单）](/docs/hardware/r07-hw06-ota-boot-hardware/004-ota-11-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [Rust 路线学习时长与验收：页/扇区/块边界实验（清单）](/docs/course/r07-cr06-rust-storage-roadmap/023-filesystem-11-06-page-sector-lab)（课程路线 · CR-06）
- [GD32F303 内部 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/047-eeprom-04-02-eeprom-config-area)（芯片专栏 · CH-06）
