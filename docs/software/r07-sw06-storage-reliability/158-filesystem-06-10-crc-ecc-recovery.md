---
category: software
description: 坏块管理与预留区的CRC/ECC/校验和与数据恢复：面向 SW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- platform/linux
- new
title: 坏块管理与预留区：CRC/ECC/校验和与数据恢复（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 坏块管理与预留区：CRC/ECC/校验和与数据恢复（校验）

> 本页要点：坏块管理与预留区在校验场景下执行 CRC/ECC/校验和与数据恢复，核心判据是块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32，读数绑定 datasheet 口径。

 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；校验；坏块管理与预留区；MMC_EXT_CSD；UBI_PEB_HDR；fw_setenv；mount；/dev/mtd0；timer_expire_entry；ENOSPC；e5722fcf56c7；校验 928b7bae4275bda86561f7e6；指纹 d7145c5f3565360c09c34973。0x928b7bae4275bda86561f7e6 0xd7145c5f3565360c09c34973 0xe5722fcf56c7 0x928b7bae4275e5722f。

## 知识点 1：坏块管理与预留区与CRC/ECC/校验和与数据恢复的边界

对坏块管理与预留区的 CRC/ECC/校验和与数据恢复，以块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 作为验收边界，任一层不吻合就回到故障树。处理坏块管理与预留区的 CRC/ECC/校验和与数据恢复时，先固定 /dev/mtd0 电平与 MMC_EXT_CSD 复位值，与 ENOSPC 的恢复路径一并检查。

- 记录号：；对象：坏块管理与预留区（SW-06 / 文件系统与掉电一致性）。
- 关键约束：NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理。
- 目标模式：校验；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 坏块管理与预留区（SW-06）：NAND 初始坏块 2%，预留 2% 运行时替换，坏块表存 block 0/1，坏块达 5% 触发只读告警，UBI PEB 管理 |
| F2 关键条件 | 块 4096 B×256 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：坏块管理与预留区的CRC/ECC/校验和与数据恢复

在的资源预算中，坏块管理与预留区的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。若将坏块管理与预留区用于量产，提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 fw_setenv 与 ENOSPC。

- 兼容提醒：核对 /dev/mtd0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：从MMC_EXT_CSD看坏块管理与预留区的CRC/ECC/校验和与数据恢复

 面向坏块管理与预留区的 CRC/ECC/校验和与数据恢复，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，这样能解释 ENOSPC 的出现条件。就坏块管理与预留区的 CRC/ECC/校验和与数据恢复而言，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，这样能解释 ENOSPC 的出现条件。

- 平台事实：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口：坏块管理与预留区须同时核对 /dev/mtd0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- 的公式口径按块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。|
| 关键数值 | 容量与块块 4096 B×256，容量 1.00 MB；挂载与同步挂载 40 ms，fsync/commit 3.0 ms，CRC32；掉电测试随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以坏块管理与预留区数据手册为准 |

- 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：坏块管理与预留区的CRC/ECC/校验和与数据恢复边界与恢复

对坏块管理与预留区的 CRC/ECC/校验和与数据恢复，按供电、引脚、寄存器、事件逐层排除，确认 timer_expire_entry 计数与事件数一致。坏块管理与预留区的 CRC/ECC/校验和与数据恢复在里，注入 EUCLEAN 检查保护与恢复动作，恢复后按同一组用例回归。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 5：坏块管理与预留区的校验实现与代码

 面向坏块管理与预留区的 CRC/ECC/校验和与数据恢复，先执行 fw_setenv 完成最小初始化，将结果写入验收记录与归档。对坏块管理与预留区的 CRC/ECC/校验和与数据恢复，调用 mount 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 fw_setenv 并立即读回。
4. 以块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按记录块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
#  | 坏块管理与预留区 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=timer_expire_entry；fw_setenv / mount
DEV="/dev/mtd0"
echo "case= dev=$DEV block_b=4096 cap_kb=1024 cond=块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-.bin" || true
echo "expected 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：坏块管理与预留区 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EUCLEAN，再记录 块 4096 B×256 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case= batch=SW-06 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例：校验验证中坏块管理与预留区触发“ENOSPC”；现场先量 3.3 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。

## 知识点 6：坏块管理与预留区的CRC/ECC/校验和与数据恢复：期望值、容差与读数

 处理坏块管理与预留区的 CRC/ECC/校验和与数据恢复时，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32，误差超过 0.5% 时按故障树复测。在中，坏块管理与预留区的 CRC/ECC/校验和与数据恢复读数同时导出 CSV 与截图，文件名包含记录号、日期与块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。

- 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- 的数值口径为 datasheet，在块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 知识点 7：坏块管理与预留区验收清单与归档

放行前确认坏块管理与预留区的 CRC/ECC/校验和与数据恢复在冷启动 100 次中无失败，且坏块与掉电记录完整。在中，坏块管理与预留区的 CRC/ECC/校验和与数据恢复，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认坏块管理与预留区型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号已归档。
- [ ] 核对的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成校验边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向坏块管理与预留区的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的坏块管理与预留区与 CRC/ECC/校验和与数据恢复放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD UHS-I 与 1.8 V 切换：存储测试点与仪器探头（加密）](/docs/hardware/r07-hw04-sd-emmc-hardware/050-sdcard-11-16-storage-testpoint-probe)（硬件开发 · HW-04）
- [安全启动面试与流程：项目里程碑与作品（对照）](/docs/course/r07-cr10-production-interview/046-ota-09-14-storage-project-milestone)（课程路线 · CR-10）
- [nRF52 Zephyr NVS 与设置：分区表与双 Bank 启动（校验）](/docs/chips/r07-ch04-nrf-storage/027-eeprom-10-06-partition-dualbank-map)（芯片专栏 · CH-04）

---

**上一篇**：[版本迁移与配置升级：A/B 双分区与 OTA 状态机（满盘）](./157-filesystem-08-07-ab-ota-state.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[三重冗余副本与投票：二进制格式与序列化落盘（压测）](./159-filesystem-03-02-binary-format-persist.md)
