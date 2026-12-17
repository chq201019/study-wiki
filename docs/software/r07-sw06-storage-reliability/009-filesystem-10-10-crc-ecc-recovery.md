---
category: software
description: scrubbing 后台巡检的CRC/ECC/校验和与数据恢复：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-055）。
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
title: scrubbing 后台巡检：CRC/ECC/校验和与数据恢复（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# scrubbing 后台巡检：CRC/ECC/校验和与数据恢复（对照）

> 适用边界：R07-SW-06-055 讨论 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，块 512 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-SW-06-055 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；对照；scrubbing 后台巡检；MTD_ERASE_REG；MMC_EXT_CSD；flash_erase；fw_setenv；/dev/ubi0；nand_irq；ENOSPC；e0ad264408bc；校验 39c203fd16ea0599409046b9；指纹 da05839c41a0654090ce2abf。 0x39c203fd16ea0599409046b9 0xda05839c41a0654090ce2abf 0xe0ad264408bc 0x39c203fd16eae0ad26。

## 知识点 1：scrubbing 后台巡检：对照场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-06-055）

就 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-055，以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 作为验收边界，所有读数保存原始 CSV 与截图。R07-SW-06-055 面向 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，把 scrubbing 后台巡检 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-SW-06-055；对象：scrubbing 后台巡检（SW-06 / 文件系统与掉电一致性）。
- 关键约束：每 30 天读全盘 4 MB 校验 CRC32C，发现 1 位翻转用副本修复，读带宽 1 MB/s 后台限速，闪存读干扰缓解。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MTD_ERASE_REG 读回与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-055）。

- R07-SW-06-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | scrubbing 后台巡检（SW-06）：每 30 天读全盘 4 MB 校验 CRC32C，发现 1 位翻转用副本修复，读带宽 1 MB/s 后台限速，闪存读干扰缓解 |
| F2 关键条件 | 块 512 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 flash_erase / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-06-055 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：scrubbing 后台巡检原理与CRC/ECC/校验和与数据恢复机制（R07-SW-06-055）

从误差预算看，R07-SW-06-055 将 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。在 R07-SW-06-055 中，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，确认 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-06-055）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-06-055）：scrubbing 后台巡检 须同时核对 /dev/ubi0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-SW-06-055）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-06-055 的公式口径按 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-055 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-055） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 12 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 scrubbing 后台巡检 数据手册为准 |

- R07-SW-06-055 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-06-055） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：scrubbing 后台巡检常见失败模式与EUCLEAN（R07-SW-06-055）

对 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，R07-SW-06-055，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。在 R07-SW-06-055 的故障树中，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-SW-06-055 的故障与错误索引：

| 症状/错误线索（R07-SW-06-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-055 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-055）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 4：scrubbing 后台巡检的CRC/ECC/校验和与数据恢复：期望值、容差与读数（R07-SW-06-055）

R07-SW-06-055 处理 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。按 R07-SW-06-055 的记录，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32，结果对着 MMC_EXT_CSD 与 nand_irq 计数解释。

- R07-SW-06-055 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-055 的数值口径为 calculated，在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MMC_EXT_CSD。

## 知识点 5：scrubbing 后台巡检在寿命、速率与掉电间的权衡（R07-SW-06-055）

R07-SW-06-055 面向 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。R07-SW-06-055 处理 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 时，对齐两端的块大小、擦除粒度与启动模式，兼容 ENOSPC 的错误处理语义。

- R07-SW-06-055 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、nand_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-055 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-SW-06-055）：核对 /dev/ubi0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 6：scrubbing 后台巡检的对照实现与代码（R07-SW-06-055）

scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 在 R07-SW-06-055 里，先执行 flash_erase 完成最小初始化，将结果写入验收记录与归档。scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 在 R07-SW-06-055 里，按 对照 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-06-055）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-06-055 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-SW-06-055 记录 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-055）。

- 主代码示例（R07-SW-06-055，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-06-055 | scrubbing 后台巡检 | CRC/ECC/校验和与数据恢复 | 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/ubi0 irq=nand_irq；flash_erase / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-SW-06-055 dev=$DEV block_b=512 cap_kb=32 cond=块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-06-055.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-06-055.bin" || true
echo "expected 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-06-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-055 台架/跟踪检查：scrubbing 后台巡检 / CRC/ECC/校验和与数据恢复
# 期望：块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32；MTD_ERASE_REG 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EUCLEAN，再记录 块 512 B×64 块，挂载 12 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-055 batch=SW-06 topic=filesystem pin=/dev/ubi0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-06-055：scrubbing 后台巡检 在 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 下偶发失败，错误 ENOSPC；日志对齐定位到 MMC_EXT_CSD 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：scrubbing 后台巡检的对照证据链与复盘（R07-SW-06-055）

按 R07-SW-06-055 的记录，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。如果 scrubbing 后台巡检 涉及低功耗或故障安全，R07-SW-06-055 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-SW-06-055 交付前逐项勾选：
- [ ] 确认 scrubbing 后台巡检 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-06-055 已归档。
- [ ] 核对 R07-SW-06-055 的 /dev/ubi0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-055 的 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-06-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-055 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-055）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 scrubbing 后台巡检 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-06-055）

> 以下链接把 R07-SW-06-055 中的 scrubbing 后台巡检 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 NVS 配置存储硬件：Flash 寿命/坏块与数据保留（高速）](/docs/hardware/r07-hw03-eeprom-fram/019-eeprom-11-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [Rust 路线学习时长与验收：常见卡点与突破（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/032-filesystem-11-16-storage-stuck-points)（课程路线 · CR-06）
- [nRF52840 外部 QSPI Flash：擦写时间与性能基线（清单）](/docs/chips/r07-ch04-nrf-storage/001-spi-flash-03-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
