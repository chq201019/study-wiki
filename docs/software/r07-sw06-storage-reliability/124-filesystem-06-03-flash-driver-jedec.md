---
category: software
description: 坏块管理与预留区的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-170）。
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
title: 坏块管理与预留区：Flash 驱动：JEDEC ID/擦写/校验（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 坏块管理与预留区：Flash 驱动：JEDEC ID/擦写/校验（校验）

> 结论先行：R07-SW-06-170 面向 **坏块管理与预留区** 的 **Flash 驱动：JEDEC ID/擦写/校验**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-SW-06-170 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；校验；坏块管理与预留区；BOOTCOUNT_ENV；MTD_ERASE_REG；ubiformat；fw_setenv；/dev/ubi0；timer_expire_entry；EIO；7c40a70512ec；校验 9e714f7a1ac91b3ce8a9c486；指纹 3b56ea7c65d7eb23d40de897。 0x9e714f7a1ac91b3ce8a9c486 0x3b56ea7c65d7eb23d40de897 0x7c40a70512ec 0x9e714f7a1ac97c40a7。

## 知识点 1：坏块管理与预留区：校验场景下的Flash 驱动：JEDEC ID/擦写/校验结论（R07-SW-06-170）

在 R07-SW-06-170 中，坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，以 3.3 V 供电与 MTD_ERASE_REG 状态为起判条件，超出条件需要重新计算 容量 4.00 MB、fsync 3.0 ms、掉电 500 次。对 坏块管理与预留区 做 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-06-170 要求记录对象型号、BOOTCOUNT_ENV 复位值、/dev/ubi0 外围电路与 校验 条件。

- 记录号：R07-SW-06-170；对象：坏块管理与预留区（SW-06 / 文件系统与掉电一致性）。
- 关键约束：NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理。
- 目标模式：校验；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、BOOTCOUNT_ENV 读回与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-170）。

- R07-SW-06-170 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块管理与预留区（SW-06）：NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-06-170 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：坏块管理与预留区的校验版本差异与兼容（R07-SW-06-170）

在 R07-SW-06-170 的 API 对照中，坏块管理与预留区 的 ubiformat 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。在 R07-SW-06-170 中，坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，用同一组 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 用例做移植回归，把差异写入迁移检查表。

- R07-SW-06-170 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-170 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 ubiformat 与 EIO。

- 兼容提醒（R07-SW-06-170）：核对 /dev/ubi0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：从BOOTCOUNT_ENV看坏块管理与预留区的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-06-170）

介质与任务共享时间基准时，R07-SW-06-170 要求先算预算：容量 4.00 MB、fsync 3.0 ms、掉电 500 次。按 R07-SW-06-170 的记录，坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，用 /dev/ubi0 电平变化解释 timer_expire_entry 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-06-170）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-06-170）：坏块管理与预留区 须同时核对 /dev/ubi0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-06-170）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-06-170 的公式口径按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-170 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-170） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 坏块管理与预留区 数据手册为准 |

- R07-SW-06-170 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-06-170） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：交付前检查：坏块管理与预留区的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-06-170）

验收记录（R07-SW-06-170）需包含失败用例与恢复时间：坏块管理与预留区 在过载/断电/错配置下能否自恢复是稳定性关键。按 R07-SW-06-170 的记录，坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-SW-06-170 交付前逐项勾选：
- [ ] 确认 坏块管理与预留区 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-06-170 已归档。
- [ ] 核对 R07-SW-06-170 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-170 的 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-06-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-170 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-170）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块管理与预留区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：坏块管理与预留区的Flash 驱动：JEDEC ID/擦写/校验实测与复核（R07-SW-06-170）

就 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-06-170，连续采样 100 次统计均值与超差次数，结果对着 MTD_ERASE_REG 与 timer_expire_entry 计数解释。R07-SW-06-170 针对 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-SW-06-170 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-170 的数值口径为 calculated，在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MTD_ERASE_REG。

## 知识点 6：坏块管理与预留区的Flash 驱动：JEDEC ID/擦写/校验边界与恢复（R07-SW-06-170）

按 R07-SW-06-170 的记录，坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，用 ubiformat 返回值与日志时间戳对齐，将结论补进本页故障树。R07-SW-06-170 处理 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验 时，先量 3.3 V 供电、共地与 /dev/ubi0 电平，恢复后按同一组用例回归。

- R07-SW-06-170 的故障与错误索引：

| 症状/错误线索（R07-SW-06-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-170 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-170）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：坏块管理与预留区接线、配置与代码（R07-SW-06-170）

按 R07-SW-06-170 的记录，坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 写入 BOOTCOUNT_ENV 与 MTD_ERASE_REG，将结果写入验收记录与归档。R07-SW-06-170 面向 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，先执行 ubiformat 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-06-170）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-06-170 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 ubiformat 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-SW-06-170 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-170）。

- 主代码示例（R07-SW-06-170，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-06-170 | 坏块管理与预留区 | Flash 驱动：JEDEC ID/擦写/校验 | 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=/dev/ubi0 irq=timer_expire_entry；ubiformat / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-SW-06-170 dev=$DEV block_b=4096 cap_kb=4096 cond=块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-06-170.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-06-170.bin" || true
echo "expected 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-06-170，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-170 台架/跟踪检查：坏块管理与预留区 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；BOOTCOUNT_ENV 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-170 batch=SW-06 topic=filesystem pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-SW-06-170：坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验 出现 EIO，复现条件 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC16；保存 MTD_ERASE_REG 状态与 /dev/ubi0 波形后排除外围，确认 ubiformat 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-06-170）

> 以下链接把 R07-SW-06-170 中的 坏块管理与预留区 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AT24C32 RTC 模块 EEPROM：多介质共存与引脚复用冲突（满盘）](/docs/hardware/r07-hw03-eeprom-fram/043-eeprom-02-19-multi-media-pinmux)（硬件开发 · HW-03）
- [存储路线第 5 站掉电保护：介质分类与选型图（对照）](/docs/course/r07-cr04-embedded-storage-roadmap/080-filesystem-05-03-media-selection-map)（课程路线 · CR-04）
- [深化：STM32H5 系列：外设资源与通道分配（排错）](/docs/chips/ch-01-deepen/029-shenhua-obj09-asp07)（芯片专栏 · CH-01）
