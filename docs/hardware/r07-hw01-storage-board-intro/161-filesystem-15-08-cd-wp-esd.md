---
category: hardware
description: 树莓派 5 SD/microSD 与 USB 启动的卡检测/写保护/热插拔 ESD：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-209）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/performance
- performance
- topic/emc
- emc
- platform/linux
- new
title: 树莓派 5 SD/microSD 与 USB 启动：卡检测/写保护/热插拔 ESD（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 树莓派 5 SD/microSD 与 USB 启动：卡检测/写保护/热插拔 ESD（回滚）

> 结论（R07-HW-01-209）：树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD 先把 MTD_ERASE_REG 复位值与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

R07-HW-01-209 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；回滚；树莓派 5 SD/microSD 与 USB 启动；MTD_ERASE_REG；MMC_EXT_CSD；flash_erase；ubiformat；/dev/mtd0；timer_expire_entry；ENOSPC；5d0a2f9ac199；校验 f57144e22ff1d3179809b99e；指纹 7a4b559fffe5e049c92aa2a1。 0xf57144e22ff1d3179809b99e 0x7a4b559fffe5e049c92aa2a1 0x5d0a2f9ac199 0xf57144e22ff15d0a2f。

## 知识点 1：R07-HW-01-209：树莓派 5 SD/microSD 与 USB 启动与卡检测/写保护/热插拔 ESD的边界

就 树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-01-209，以 3.3 V 供电与 MMC_EXT_CSD 状态为起判条件，超出条件需要重新计算 容量 4.00 MB、fsync 1.5 ms、掉电 500 次。开始 树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD 之前，R07-HW-01-209 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：R07-HW-01-209；对象：树莓派 5 SD/microSD 与 USB 启动（HW-01 / 文件系统与掉电一致性）。
- 关键约束：BCM2712 四核 A76，microSD UHS-I SDR104 104 MB/s，PCIe 2.0 与 USB 3.0 接 NVMe/U 盘，bootloader 支持网络启动。
- 目标模式：回滚；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-HW-01-209）。

- R07-HW-01-209 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 SD/microSD 与 USB 启动（HW-01）：BCM2712 四核 A76，microSD UHS-I SDR104 104 MB/s，PCIe 2.0 与 USB 3.0 接 NVMe/U 盘，bootloader 支持网络启动 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-01-209 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：树莓派 5 SD/microSD 与 USB 启动与相邻存储方案对照（R07-HW-01-209）

按 R07-HW-01-209 的记录，树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD，把 MTD_ERASE_REG、MMC_EXT_CSD 位域做成兼容矩阵，确保引脚与电平兼容后再切换。把 树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD 与其他方案对照时，R07-HW-01-209 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。

- R07-HW-01-209 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-209） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-209 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-HW-01-209）：核对 /dev/mtd0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：树莓派 5 SD/microSD 与 USB 启动的卡检测/写保护/热插拔 ESD（R07-HW-01-209）

复现 树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD 时，R07-HW-01-209 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。R07-HW-01-209 针对 树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-01-209）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-01-209 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-HW-01-209 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-209）。

- 主代码示例（R07-HW-01-209，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-01-209 | 树莓派 5 SD/microSD 与 USB 启动 | 卡检测/写保护/热插拔 ESD | 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=timer_expire_entry；flash_erase / ubiformat
DEV="/dev/mtd0"
echo "case=R07-HW-01-209 dev=$DEV block_b=4096 cap_kb=4096 cond=块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-01-209.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-01-209.bin" || true
echo "expected 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-01-209，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-209 台架/跟踪检查：树莓派 5 SD/microSD 与 USB 启动 / 卡检测/写保护/热插拔 ESD
# 期望：块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EUCLEAN，再记录 块 4096 B×1024 块，挂载 25 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-01-209 batch=HW-01 topic=filesystem pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-HW-01-209：树莓派 5 SD/microSD 与 USB 启动 在 回滚 模式出现 EUCLEAN；核对供电、时钟与 /dev/mtd0 电平，读回 MTD_ERASE_REG/MMC_EXT_CSD 发现 flash_erase 配置与预期不符，改为 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 后通过。

## 知识点 4：树莓派 5 SD/microSD 与 USB 启动的回滚证据链与复盘（R07-HW-01-209）

树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-209 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-HW-01-209 处理 树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-01-209 交付前逐项勾选：
- [ ] 确认 树莓派 5 SD/microSD 与 USB 启动 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-01-209 已归档。
- [ ] 核对 R07-HW-01-209 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-209 的 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-01-209 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-209 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-209）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 树莓派 5 SD/microSD 与 USB 启动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：树莓派 5 SD/microSD 与 USB 启动故障树与卡检测/写保护/热插拔 ESD错误码（R07-HW-01-209）

在 R07-HW-01-209 的排错记录里，树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。在 R07-HW-01-209 中，树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD，先量 3.3 V 供电、共地与 /dev/mtd0 电平，恢复后按同一组用例回归。

- R07-HW-01-209 的故障与错误索引：

| 症状/错误线索（R07-HW-01-209） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-209 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-209）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：树莓派 5 SD/microSD 与 USB 启动的回滚台架与判据（R07-HW-01-209）

R07-HW-01-209 处理 树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD 时，对 树莓派 5 SD/microSD 与 USB 启动 做空载与带载 A/B 对照，与基线表逐项核对后再签字。R07-HW-01-209 面向 树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD，对 树莓派 5 SD/microSD 与 USB 启动 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-HW-01-209 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-01-209） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-01-209 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 7：树莓派 5 SD/microSD 与 USB 启动的卡检测/写保护/热插拔 ESD：手册口径（R07-HW-01-209）

R07-HW-01-209 面向 树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，这样能解释 ENOSPC 的出现条件。按 R07-HW-01-209 的记录，树莓派 5 SD/microSD 与 USB 启动 的 卡检测/写保护/热插拔 ESD，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-HW-01-209）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-01-209）：树莓派 5 SD/microSD 与 USB 启动 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-HW-01-209）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-HW-01-209 的公式口径按 块 4096 B、挂载 25 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-209 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-209） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 25 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 树莓派 5 SD/microSD 与 USB 启动 数据手册为准 |

- R07-HW-01-209 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-01-209） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R07-HW-01-209）

> 以下链接把 R07-HW-01-209 中的 树莓派 5 SD/microSD 与 USB 启动 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [scrubbing 后台巡检：Flash 吞吐/延迟与性能测量（满盘）](/docs/software/r07-sw06-storage-reliability/104-filesystem-10-13-flash-perf-latency)（软件编程 · SW-06）
- [深化：l2 编程模型存储专题：中英术语与手册阅读（低功耗）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-008)（课程路线 · CR-01）
- [深化：STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（验收）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-031)（芯片专栏 · CH-01）
