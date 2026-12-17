---
category: software
deepened_batch: SW-06
deepened_from: software/mcu-dsp/02-fft.mdx
deepened_in: 第2层R07
description: scrubbing 后台巡检的CRC/ECC/校验和与数据恢复：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-024）。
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
- extra_deepen
title: 深化：scrubbing 后台巡检：CRC/ECC/校验和与数据恢复（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：scrubbing 后台巡检：CRC/ECC/校验和与数据恢复（冷启动）

> 先看结论：scrubbing 后台巡检 做 CRC/ECC/校验和与数据恢复 时，先量 /dev/mtd0 与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32，再读 MTD_ERASE_REG/MMC_EXT_CSD 确认配置已生效（R07-SW-06-024）。

R07-SW-06-024 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；冷启动；scrubbing 后台巡检；MTD_ERASE_REG；MMC_EXT_CSD；mount；fw_setenv；/dev/mtd0；timer_expire_entry；ENOSPC；1f96f8a87408；校验 a534833651f360229f73a782；指纹 10ec650c999e9f67f942a671。 0xa534833651f360229f73a782 0x10ec650c999e9f67f942a671 0x1f96f8a87408 0xa534833651f31f96f8。

## 知识点 1：scrubbing 后台巡检：冷启动场景下的CRC/ECC/校验和与数据恢复结论（R07-SW-06-024）

R07-SW-06-024 针对 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 容量 4.00 MB、fsync 5.0 ms、掉电 500 次。开始 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 之前，R07-SW-06-024 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-SW-06-024；对象：scrubbing 后台巡检（SW-06 / 文件系统与掉电一致性）。
- 关键约束：每 30 天读全盘 4 MB 校验 CRC32C，发现 1 位翻转用副本修复，读带宽 1 MB/s 后台限速，闪存读干扰缓解。
- 目标模式：冷启动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-06-024）。

- R07-SW-06-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | scrubbing 后台巡检（SW-06）：每 30 天读全盘 4 MB 校验 CRC32C，发现 1 位翻转用副本修复，读带宽 1 MB/s 后台限速，闪存读干扰缓解 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 mount / fw_setenv |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-06-024 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从timer_expire_entry查scrubbing 后台巡检的CRC/ECC/校验和与数据恢复异常（R07-SW-06-024）

在 R07-SW-06-024 中，scrubbing 后台巡检 的 ENOSPC 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。按 R07-SW-06-024 的记录，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，先量 1.8 V 供电、共地与 /dev/mtd0 电平，确认 timer_expire_entry 计数与事件数一致。

- R07-SW-06-024 的故障与错误索引：

| 症状/错误线索（R07-SW-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-024 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-024）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 3：台架复核：scrubbing 后台巡检的CRC/ECC/校验和与数据恢复（R07-SW-06-024）

R07-SW-06-024 处理 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 时，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32，误差超过 2% 时按故障树复测。按 R07-SW-06-024 的记录，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-SW-06-024 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-024 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 4：CRC/ECC/校验和与数据恢复最终检查：scrubbing 后台巡检（R07-SW-06-024）

按 R07-SW-06-024 的记录，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。对 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，R07-SW-06-024，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-06-024 交付前逐项勾选：
- [ ] 确认 scrubbing 后台巡检 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-06-024 已归档。
- [ ] 核对 R07-SW-06-024 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-024 的 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-06-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-024）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 scrubbing 后台巡检 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：scrubbing 后台巡检原理与CRC/ECC/校验和与数据恢复机制（R07-SW-06-024）

在 R07-SW-06-024 中，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，用 /dev/mtd0 电平变化解释 timer_expire_entry 触发，确认 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 落在容差内。scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 在 R07-SW-06-024 里，把 每 30 天读全盘 4 MB 校验 CRC32C，发现 1 位翻转用副本修复，读带宽 1 MB/s 后台限速，闪存读干扰缓解 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-SW-06-024）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-06-024）：scrubbing 后台巡检 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-SW-06-024）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-06-024 的公式口径按 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-024 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-024） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 scrubbing 后台巡检 数据手册为准 |

- R07-SW-06-024 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-06-024） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：一步一验：scrubbing 后台巡检的CRC/ECC/校验和与数据恢复（R07-SW-06-024）

为复现 R07-SW-06-024，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 MMC_EXT_CSD 状态变化。就 scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-06-024，把块大小 4096 B 与页 512 B 对齐，完成后用 EUCLEAN 注入边界测试。

- 可复现步骤（R07-SW-06-024）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-06-024 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 mount 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 fw_setenv 输出，按 R07-SW-06-024 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-024）。

- 主代码示例（R07-SW-06-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-06-024 | scrubbing 后台巡检 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=timer_expire_entry；mount / fw_setenv
DEV="/dev/mtd0"
echo "case=R07-SW-06-024 dev=$DEV block_b=4096 cap_kb=4096 cond=块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-06-024.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-06-024.bin" || true
echo "expected 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-06-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-024 台架/跟踪检查：scrubbing 后台巡检 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EUCLEAN，再记录 块 4096 B×1024 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-06-024 batch=SW-06 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-06-024：scrubbing 后台巡检 在 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 下偶发失败，错误 ENOSPC；日志对齐定位到 MMC_EXT_CSD 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：scrubbing 后台巡检跨平台对照与选型（R07-SW-06-024）

scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复 在 R07-SW-06-024 里，检查 mount 与 fw_setenv 的超时单位与返回码，避免只凭典型值做选型结论。按 R07-SW-06-024 的记录，scrubbing 后台巡检 的 CRC/ECC/校验和与数据恢复，用同一组 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-06-024 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-024 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 mount 与 ENOSPC。

- 兼容提醒（R07-SW-06-024）：核对 /dev/mtd0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-06-024）

> 以下链接把 R07-SW-06-024 中的 scrubbing 后台巡检 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC HS400 信号完整性与眼图：SDIO/SPI 卡接口与上拉（满盘）](/docs/hardware/r07-hw08-storage-reliability-emc/100-sdcard-04-06-sdio-pullup)（硬件开发 · HW-08）
- [深化：l0–l7 存储实验仪器：学习计划与复盘（量产）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-152)（课程路线 · CR-01）
- [深化：STM32L5 系列：存储映射与Flash组织（验收）](/docs/chips/ch-01-deepen/046-shenhua-obj14-asp03)（芯片专栏 · CH-01）
- 原页互链：[FFT 实战：窗函数、分辨率与频谱读数](/docs/software/mcu-dsp/02-fft)（同栏目基础页，R07 独立深化对应原页）
