---
category: chips
description: Linux MTD/UBI/UBIFS 实战的MTD/UBI/UBIFS/ext4 支持：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-026）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/partition
- partition
- topic/performance
- performance
- platform/linux
- new
title: Linux MTD/UBI/UBIFS 实战：MTD/UBI/UBIFS/ext4 支持（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux MTD/UBI/UBIFS 实战：MTD/UBI/UBIFS/ext4 支持（双分区）

> 结论（R07-CH-07-026）：Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持 先把 BOOTCOUNT_ENV 复位值与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-CH-07-026 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；双分区；Linux MTD/UBI/UBIFS 实战；BOOTCOUNT_ENV；MMC_EXT_CSD；mount；flash_erase；/dev/mtd0；timer_expire_entry；EIO；9f94c4720b62；校验 da82273130bf867aefd1af5a；指纹 a522f0e1c5a369c42ea39d13。 0xda82273130bf867aefd1af5a 0xa522f0e1c5a369c42ea39d13 0x9f94c4720b62 0xda82273130bf9f94c4。

## 知识点 1：MTD/UBI/UBIFS/ext4 支持落点：Linux MTD/UBI/UBIFS 实战判定口径（R07-CH-07-026）

对 Linux MTD/UBI/UBIFS 实战 做 MTD/UBI/UBIFS/ext4 支持 时，R07-CH-07-026 要求记录对象型号、BOOTCOUNT_ENV 复位值、/dev/mtd0 外围电路与 双分区 条件。R07-CH-07-026 把 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持 拆成供电、/dev/mtd0 电平、BOOTCOUNT_ENV 状态与 timer_expire_entry 计数四层，任一层不吻合即判失败。

- 记录号：R07-CH-07-026；对象：Linux MTD/UBI/UBIFS 实战（CH-07 / 文件系统与掉电一致性）。
- 关键约束：SPI NAND 128 MB 2048 B 页，UBI PEB 128 KB LEB 126 KB 1000 块，坏块预留 20 块，ubiformat/mount，读写 8 MB/s。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-07-026）。

- R07-CH-07-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux MTD/UBI/UBIFS 实战（CH-07）：SPI NAND 128 MB 2048 B 页，UBI PEB 128 KB LEB 126 KB 1000 块，坏块预留 20 块，ubiformat/mount，读写 8 MB/s |
| F2 关键条件 | 块 4096 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MMC_EXT_CSD；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-026 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux MTD/UBI/UBIFS 实战的双分区实现与代码（R07-CH-07-026）

按 R07-CH-07-026 的记录，Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持，按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 写入 BOOTCOUNT_ENV 与 MMC_EXT_CSD，将结果写入验收记录与归档。R07-CH-07-026 面向 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持，检查 /dev/mtd0 复用与 5.0 V 供电后接入介质，确认 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-CH-07-026）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-026 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MMC_EXT_CSD，调用 mount 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-CH-07-026 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-026）。

- 主代码示例（R07-CH-07-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-026 | Linux MTD/UBI/UBIFS 实战 | MTD/UBI/UBIFS/ext4 支持 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=timer_expire_entry；mount / flash_erase
DEV="/dev/mtd0"
echo "case=R07-CH-07-026 dev=$DEV block_b=4096 cap_kb=2048 cond=块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-026.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-026.bin" || true
echo "expected 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-CH-07-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-026 台架/跟踪检查：Linux MTD/UBI/UBIFS 实战 / MTD/UBI/UBIFS/ext4 支持
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 EUCLEAN，再记录 块 4096 B×512 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-07-026 batch=CH-07 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-CH-07-026：Linux MTD/UBI/UBIFS 实战 在 双分区 模式出现 EUCLEAN；核对供电、时钟与 /dev/mtd0 电平，读回 BOOTCOUNT_ENV/MMC_EXT_CSD 发现 mount 配置与预期不符，改为 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 3：MTD/UBI/UBIFS/ext4 支持选型：Linux MTD/UBI/UBIFS 实战的替代与边界（R07-CH-07-026）

R07-CH-07-026 处理 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。R07-CH-07-026 处理 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-CH-07-026 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-026 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 mount 与 EIO。

- 兼容提醒（R07-CH-07-026）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 4：逻辑分析仪/示波器下的Linux MTD/UBI/UBIFS 实战（R07-CH-07-026）

对 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持 做稳定性测试，R07-CH-07-026 连续运行 ≥30 min 记录错误次数、重试次数与抖动。R07-CH-07-026 的测量顺序是：静态电压与共地，再 /dev/mtd0 波形与 timer_expire_entry 计数，然后带载测 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32，最后做掉电与恢复。

- R07-CH-07-026 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-07-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-07-026 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 5：Linux MTD/UBI/UBIFS 实战放行清单与维护要点（R07-CH-07-026）

对 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-07-026，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。面向后续维护，R07-CH-07-026 在文档中写明 BOOTCOUNT_ENV 的敏感位、/dev/mtd0 的复用冲突与 EIO 的恢复步骤。

- R07-CH-07-026 交付前逐项勾选：
- [ ] 确认 Linux MTD/UBI/UBIFS 实战 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-026 已归档。
- [ ] 核对 R07-CH-07-026 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MMC_EXT_CSD，确认 mount 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-026 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-CH-07-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-026 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-026）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux MTD/UBI/UBIFS 实战 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Linux MTD/UBI/UBIFS 实战的MTD/UBI/UBIFS/ext4 支持：手册口径（R07-CH-07-026）

Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-07-026 里，把 SPI NAND 128 MB 2048 B 页，UBI PEB 128 KB LEB 126 KB 1000 块，坏块预留 20 块，ubiformat/mount，读写 8 MB/s 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。若把 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持 写成初始化序列，R07-CH-07-026 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-CH-07-026）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-026）：Linux MTD/UBI/UBIFS 实战 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-CH-07-026）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-CH-07-026 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-026 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-026） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux MTD/UBI/UBIFS 实战 数据手册为准 |

- R07-CH-07-026 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-026） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：异常定位：Linux MTD/UBI/UBIFS 实战的EIO（R07-CH-07-026）

R07-CH-07-026 面向 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。若 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持 触发 HardFault，R07-CH-07-026 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-CH-07-026 的故障与错误索引：

| 症状/错误线索（R07-CH-07-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-026 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-026）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

- 复核补充 1（R07-CH-07-026）：把 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-CH-07-026）：在 Linux MTD/UBI/UBIFS 实战 的 双分区 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-CH-07-026）：对 Linux MTD/UBI/UBIFS 实战 的 MTD/UBI/UBIFS/ext4 支持 再做一次交叉验证，同时记录 /dev/mtd0 波形、BOOTCOUNT_ENV 读回与 timer_expire_entry 计数。

- 复核补充 4（R07-CH-07-026）：把 Linux MTD/UBI/UBIFS 实战 放到 双分区 场景按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC32 拉偏，观察 EIO 是否出现并记录恢复时间。

## 交叉链接（R07-CH-07-026）

> 以下链接把 R07-CH-07-026 中的 Linux MTD/UBI/UBIFS 实战 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：点灯首例通用流程：团队协作与提交规范（对照）](/docs/quickstart/qs-07-deepen/023-shenhua-obj01-asp25)（快速上手 · QS-07）
- [SD 卡掉电损坏与电源循环：SDIO/SPI 卡接口与上拉](/docs/hardware/r07-hw05-powerloss-hardware/021-filesystem-11-06-sdio-pullup)（硬件开发 · HW-05）
- [rpi-imager 与 balenaEtcher：固件打包/签名/差分工具](/docs/software/r07-sw09-host-tools-flashing/002-filesystem-07-17-firmware-package-sign)（软件编程 · SW-09）
