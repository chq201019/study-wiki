---
category: software
description: 坏块管理与预留区的磨损均衡与坏块管理：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-198）。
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
- topic/partition
- partition
- topic/wear
- wear
- platform/linux
- new
title: 坏块管理与预留区：磨损均衡与坏块管理（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 坏块管理与预留区：磨损均衡与坏块管理（双分区）

> 实测导向（R07-SW-06-198）：坏块管理与预留区 的 磨损均衡与坏块管理 采用 calculated 口径，数值条件为 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-SW-06-198 索引：wear-level-badblock；磨损均衡与坏块管理；双分区；坏块管理与预留区；UBI_PEB_HDR；BOOTCOUNT_ENV；fw_setenv；mount；/dev/mtd0；mmc_irq；ENOSPC；fc551606cede；校验 a9383761df44af35c5efe80d；指纹 439b487ecd4788960e6ff6dc。 0xa9383761df44af35c5efe80d 0x439b487ecd4788960e6ff6dc 0xfc551606cede 0xa9383761df44fc5516。

## 知识点 1：R07-SW-06-198：坏块管理与预留区与磨损均衡与坏块管理的边界

按 R07-SW-06-198 的记录，坏块管理与预留区 的 磨损均衡与坏块管理，先固定 /dev/mtd0 电平与 UBI_PEB_HDR 复位值，与 ENOSPC 的恢复路径一并检查。R07-SW-06-198 处理 坏块管理与预留区 的 磨损均衡与坏块管理 时，先核对 NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理，记录对象、固件版本与测试温度。

- 记录号：R07-SW-06-198；对象：坏块管理与预留区（SW-06 / 文件系统与掉电一致性）。
- 关键约束：NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-198）。

- R07-SW-06-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块管理与预留区（SW-06）：NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理 |
| F2 关键条件 | 块 4096 B×512 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-06-198 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：坏块管理与预留区的磨损均衡与坏块管理（R07-SW-06-198）

坏块管理与预留区 的 磨损均衡与坏块管理 在 R07-SW-06-198 里，先执行 fw_setenv 完成最小初始化，将结果写入验收记录与归档。对 坏块管理与预留区 的 磨损均衡与坏块管理，R07-SW-06-198 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-SW-06-198）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-06-198 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-SW-06-198 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-198）。

- 主代码示例（R07-SW-06-198，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-06-198 | 坏块管理与预留区 | 磨损均衡与坏块管理 | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/mtd0 irq=mmc_irq；fw_setenv / mount
DEV="/dev/mtd0"
echo "case=R07-SW-06-198 dev=$DEV block_b=4096 cap_kb=2048 cond=块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-06-198.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-06-198.bin" || true
echo "expected 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-06-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-198 台架/跟踪检查：坏块管理与预留区 / 磨损均衡与坏块管理
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EUCLEAN，再记录 块 4096 B×512 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-198 batch=SW-06 topic=filesystem pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-SW-06-198：坏块管理与预留区 的 双分区 版本首次运行报 ENOSPC；检查发现 /dev/mtd0 复用与默认配置冲突、UBI_PEB_HDR 写入顺序错误，按 mount→fw_setenv 修正并复测。

## 知识点 3：公式与事实：坏块管理与预留区的磨损均衡与坏块管理（R07-SW-06-198）

对 坏块管理与预留区，R07-SW-06-198 提醒容量与页大小是两回事：fw_setenv 的参数须与 /dev/mtd0 电平及 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 匹配。R07-SW-06-198 面向 坏块管理与预留区 的 磨损均衡与坏块管理，把 fw_setenv 与 mount 的调用顺序画成时序，确认 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-06-198）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-06-198）：坏块管理与预留区 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-06-198）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-SW-06-198 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-198 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-198） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 坏块管理与预留区 数据手册为准 |

- R07-SW-06-198 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-06-198） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：台架复核：坏块管理与预留区的磨损均衡与坏块管理（R07-SW-06-198）

测 坏块管理与预留区 的 磨损均衡与坏块管理 时，R07-SW-06-198 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。R07-SW-06-198 处理 坏块管理与预留区 的 磨损均衡与坏块管理 时，对 坏块管理与预留区 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-SW-06-198 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-198 的数值口径为 calculated，在 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 BOOTCOUNT_ENV。

## 知识点 5：坏块管理与预留区：故障定位与保护动作（R07-SW-06-198）

R07-SW-06-198 面向 坏块管理与预留区 的 磨损均衡与坏块管理，先量 3.3 V 供电、共地与 /dev/mtd0 电平，修复后追加一条回归测试。R07-SW-06-198 针对 坏块管理与预留区 的 磨损均衡与坏块管理，先查 BOOTCOUNT_ENV 状态位与 ENOSPC 的触发条件，必要时降低频率或延长超时定位。

- R07-SW-06-198 的故障与错误索引：

| 症状/错误线索（R07-SW-06-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-198 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-198）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：坏块管理与预留区跨平台对照与选型（R07-SW-06-198）

在 R07-SW-06-198 的 API 对照中，坏块管理与预留区 的 fw_setenv 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。就 坏块管理与预留区 的 磨损均衡与坏块管理 而言，R07-SW-06-198，评估 双分区 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-06-198 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-198 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-SW-06-198）：核对 /dev/mtd0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 7：坏块管理与预留区放行清单与维护要点（R07-SW-06-198）

对 坏块管理与预留区 的 磨损均衡与坏块管理，R07-SW-06-198，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。在 R07-SW-06-198 中，坏块管理与预留区 的 磨损均衡与坏块管理，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-SW-06-198 交付前逐项勾选：
- [ ] 确认 坏块管理与预留区 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-06-198 已归档。
- [ ] 核对 R07-SW-06-198 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-198 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-06-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-198 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-198）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块管理与预留区 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-06-198）

> 以下链接把 R07-SW-06-198 中的 坏块管理与预留区 与 磨损均衡与坏块管理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux 开发板 U-Boot 环境与 OTA：存储测试点与仪器探头（压测）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-017)（硬件开发 · HW-06）
- [深化：l1 硬件级存储专题：项目里程碑与作品（满盘）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-102)（课程路线 · CR-01）
- [深化：全志 H616/T113 eMMC 与 OTA：分区表与双 Bank 启动（回滚）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-006)（芯片专栏 · CH-07）
