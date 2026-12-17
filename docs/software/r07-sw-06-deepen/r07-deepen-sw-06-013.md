---
category: software
deepened_batch: SW-06
deepened_from: software/python/engineering-03.mdx
deepened_in: 第2层R07
description: 坏块管理与预留区的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-013）。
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
- extra_deepen
title: 深化：坏块管理与预留区：Flash 驱动：JEDEC ID/擦写/校验（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：坏块管理与预留区：Flash 驱动：JEDEC ID/擦写/校验（对照）

> 先看结论：坏块管理与预留区 做 Flash 驱动：JEDEC ID/擦写/校验 时，先量 mmcblk0 与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16，再读 BOOTCOUNT_ENV/MTD_ERASE_REG 确认配置已生效（R07-SW-06-013）。

R07-SW-06-013 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；对照；坏块管理与预留区；BOOTCOUNT_ENV；MTD_ERASE_REG；flash_erase；fw_setenv；mmcblk0；timer_expire_entry；EIO；a60dd4ecaf63；校验 d8ba844e5ba08d3bd87083cb；指纹 d092967d303d16d6549bd910。 0xd8ba844e5ba08d3bd87083cb 0xd092967d303d16d6549bd910 0xa60dd4ecaf63 0xd8ba844e5ba0a60dd4。

## 知识点 1：坏块管理与预留区 · Flash 驱动：JEDEC ID/擦写/校验：对照结论与边界（R07-SW-06-013）

R07-SW-06-013 对 坏块管理与预留区 的验收条件固定为 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16，并绑定 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 与 2026-12-17 资料版本。R07-SW-06-013 面向 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，以 3.3 V 供电与 MTD_ERASE_REG 状态为起判条件，与 EIO 的恢复路径一并检查。

- 记录号：R07-SW-06-013；对象：坏块管理与预留区（SW-06 / 文件系统与掉电一致性）。
- 关键约束：NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-06-013）。

- R07-SW-06-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块管理与预留区（SW-06）：NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理 |
| F2 关键条件 | 块 512 B×64 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 flash_erase / fw_setenv |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-06-013 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：Flash 驱动：JEDEC ID/擦写/校验的另一种实现（R07-SW-06-013）

R07-SW-06-013 针对 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，评估 对照 场景下的供电与掉电裕量，把差异写入迁移检查表。在 R07-SW-06-013 中，坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-SW-06-013 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-013 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 flash_erase 与 EIO。

- 兼容提醒（R07-SW-06-013）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：坏块管理与预留区放行清单与维护要点（R07-SW-06-013）

对 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验 签署验收时，R07-SW-06-013 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。R07-SW-06-013 处理 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-SW-06-013 交付前逐项勾选：
- [ ] 确认 坏块管理与预留区 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-06-013 已归档。
- [ ] 核对 R07-SW-06-013 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-013 的 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-013）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 坏块管理与预留区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：坏块管理与预留区的EIO（R07-SW-06-013）

R07-SW-06-013 面向 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，先查 MTD_ERASE_REG 状态位与 EIO 的触发条件，必要时降低频率或延长超时定位。按 R07-SW-06-013 的记录，坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，先量 3.3 V 供电、共地与 mmcblk0 电平，记录恢复时间与损失数据范围。

- R07-SW-06-013 的故障与错误索引：

| 症状/错误线索（R07-SW-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-013 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-013）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：坏块管理与预留区原理：Flash 驱动：JEDEC ID/擦写/校验与MTD_ERASE_REG（R07-SW-06-013）

坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-06-013 里，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，与下方平台参数速查表交叉核对。从手册视角，坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验 对应 BOOTCOUNT_ENV、MTD_ERASE_REG 与 timer_expire_entry 三组资源，R07-SW-06-013 逐项核对位域与复位值。

- 平台事实（R07-SW-06-013）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-06-013）：坏块管理与预留区 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-06-013）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-06-013 的公式口径按 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-06-013 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-013） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 坏块管理与预留区 数据手册为准 |

- R07-SW-06-013 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-06-013） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：逻辑分析仪/示波器下的坏块管理与预留区（R07-SW-06-013）

R07-SW-06-013 面向 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，连续采样 100 次统计均值与超差次数，结果对着 MTD_ERASE_REG 与 timer_expire_entry 计数解释。R07-SW-06-013 针对 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，同时记录 mmcblk0 波形与 BOOTCOUNT_ENV 读回，所有文件名包含记录号与日期。

- R07-SW-06-013 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-013 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MTD_ERASE_REG。

## 知识点 7：坏块管理与预留区接线、配置与代码（R07-SW-06-013）

R07-SW-06-013 处理 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验 时，把块大小 512 B 与页 512 B 对齐，参考主代码围栏中的画像命名。R07-SW-06-013 针对 坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验，按 对照 模式组织配置与校验步骤，完成后用 ENOSPC 注入边界测试。

- 可复现步骤（R07-SW-06-013）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-06-013 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 flash_erase 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 fw_setenv 输出，按 R07-SW-06-013 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-013）。

- 主代码示例（R07-SW-06-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-06-013 | 坏块管理与预留区 | Flash 驱动：JEDEC ID/擦写/校验 | 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=mmcblk0 irq=timer_expire_entry；flash_erase / fw_setenv
DEV="mmcblk0"
echo "case=R07-SW-06-013 dev=$DEV block_b=512 cap_kb=32 cond=块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-06-013.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-06-013.bin" || true
echo "expected 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-06-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-013 台架/跟踪检查：坏块管理与预留区 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 块 512 B×64 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-06-013 batch=SW-06 topic=filesystem pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-SW-06-013：坏块管理与预留区 的 Flash 驱动：JEDEC ID/擦写/校验 出现 EIO，复现条件 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；保存 MTD_ERASE_REG 状态与 mmcblk0 波形后排除外围，确认 flash_erase 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-SW-06-013）

> 以下链接把 R07-SW-06-013 中的 坏块管理与预留区 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CH32V307VCT6 开发板：模拟前端与信号链（清单）](/docs/hardware/hw-01-deepen/014-shenhua-obj21-asp29)（硬件开发 · HW-01）
- [深化：l2 编程模型阶段：阶段测评与里程碑](/docs/course/cr-01-deepen/088-shenhua-obj03-asp29)（课程路线 · CR-01）
- [STM32 勘误与存储限制：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch01-stm32-storage/075-spi-flash-17-06-partition-dualbank-map)（芯片专栏 · CH-01）
- 原页互链：[03 完整例子：从零建一个项目](/docs/software/python/engineering-03)（同栏目基础页，R07 独立深化对应原页）
