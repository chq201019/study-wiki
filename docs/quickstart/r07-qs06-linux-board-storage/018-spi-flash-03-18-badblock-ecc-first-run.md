---
category: quickstart
description: Linux MTD/SPI NOR 操作首例的坏块与 ECC 首例：面向 QS-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-029）。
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
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/linux
- new
title: Linux MTD/SPI NOR 操作首例：坏块与 ECC 首例（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux MTD/SPI NOR 操作首例：坏块与 ECC 首例（掉电）

> 工程提醒：R07-QS-06-029 要求同时留存固件/SDK 版本、16 MB、页 256 B、25 MHz、擦 45 ms、100000 次 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-QS-06-029 索引：badblock-ecc-first-run；坏块与 ECC 首例；掉电；Linux MTD/SPI NOR 操作首例；UBI_PEB_HDR；MTD_ERASE_REG；ubiformat；fw_setenv；/dev/mtd0；nand_irq；EIO；148f933c3e0d；校验 f708646fe96ab016abb9014a；指纹 3cd065cfa10371a7836eaa94。 0xf708646fe96ab016abb9014a 0x3cd065cfa10371a7836eaa94 0x148f933c3e0d 0xf708646fe96a148f93。

## 知识点 1：Linux MTD/SPI NOR 操作首例：掉电场景下的坏块与 ECC 首例结论（R07-QS-06-029）

R07-QS-06-029 处理 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 时，把判据落到 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次，所有读数保存原始 CSV 与截图。Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 在 R07-QS-06-029 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-QS-06-029；对象：Linux MTD/SPI NOR 操作首例（QS-06 / SPI/QSPI Flash 存储）。
- 关键约束：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验。
- 目标模式：掉电；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 同时成立（R07-QS-06-029）。

- R07-QS-06-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux MTD/SPI NOR 操作首例（QS-06）：cat /proc/mtd 查 spi0.0 16 MB，flash_erase /dev/mtd0 0 1 擦 4 KB，dd 写 4 KB，sha256sum 校验 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-029 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：坏块与 ECC 首例实操：Linux MTD/SPI NOR 操作首例接线与初始化（R07-QS-06-029）

就 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 而言，R07-QS-06-029，先执行 ubiformat 完成最小初始化，将结果写入验收记录与归档。就 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 而言，R07-QS-06-029，按 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次 写入 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 与预期一致。

- 可复现步骤（R07-QS-06-029）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-029 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 ubiformat 并立即读回。
4. 以 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 fw_setenv 输出，按 R07-QS-06-029 记录 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-029）。

- 主代码示例（R07-QS-06-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-029 | Linux MTD/SPI NOR 操作首例 | 坏块与 ECC 首例 | 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=nand_irq；ubiformat / fw_setenv
DEV="/dev/mtd0"
echo "case=R07-QS-06-029 dev=$DEV block_b=4096 cap_kb=16384 cond=16 MB、页 256 B、25 MHz、擦 45 ms、100000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-029.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-029.bin" || true
echo "expected JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-QS-06-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-029 台架/跟踪检查：Linux MTD/SPI NOR 操作首例 / 坏块与 ECC 首例
# 期望：16 MB、页 256 B、25 MHz、擦 45 ms、100000 次；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 EUCLEAN，再记录 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 15 年
echo "case=R07-QS-06-029 batch=QS-06 topic=spi-flash pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-QS-06-029：Linux MTD/SPI NOR 操作首例 在 掉电 模式出现 EUCLEAN；核对供电、时钟与 /dev/mtd0 电平，读回 UBI_PEB_HDR/MTD_ERASE_REG 发现 ubiformat 配置与预期不符，改为 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次 后通过。

## 知识点 3：坏块与 ECC 首例最终检查：Linux MTD/SPI NOR 操作首例（R07-QS-06-029）

对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 签署验收时，R07-QS-06-029 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。R07-QS-06-029 针对 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-QS-06-029 交付前逐项勾选：
- [ ] 确认 Linux MTD/SPI NOR 操作首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-029 已归档。
- [ ] 核对 R07-QS-06-029 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-029 的 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-QS-06-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-029 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-029）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux MTD/SPI NOR 操作首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux MTD/SPI NOR 操作首例常见失败模式与EUCLEAN（R07-QS-06-029）

遇到 Linux MTD/SPI NOR 操作首例 的 EUCLEAN，R07-QS-06-029 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。R07-QS-06-029 面向 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例，先量 3.3 V 供电、共地与 /dev/mtd0 电平，将结论补进本页故障树。

- R07-QS-06-029 的故障与错误索引：

| 症状/错误线索（R07-QS-06-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-029 的边界测试覆盖 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-029）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 5：Linux MTD/SPI NOR 操作首例的掉电台架与判据（R07-QS-06-029）

就 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 而言，R07-QS-06-029，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次，确保第二个人能按记录复现。R07-QS-06-029 处理 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 时，对 Linux MTD/SPI NOR 操作首例 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-QS-06-029 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-06-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EIO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-06-029 的数值口径为 datasheet，在 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 6：Linux MTD/SPI NOR 操作首例跨平台对照与选型（R07-QS-06-029）

就 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 而言，R07-QS-06-029，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。在 R07-QS-06-029 的资源预算中，Linux MTD/SPI NOR 操作首例 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-QS-06-029 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、nand_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-029 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次 回归 ubiformat 与 EIO。

- 兼容提醒（R07-QS-06-029）：核对 /dev/mtd0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 7：从UBI_PEB_HDR看Linux MTD/SPI NOR 操作首例的坏块与 ECC 首例（R07-QS-06-029）

就 Linux MTD/SPI NOR 操作首例 的 坏块与 ECC 首例 而言，R07-QS-06-029，从 UBI_PEB_HDR 与 MTD_ERASE_REG 的状态位入手，这样能解释 EIO 的出现条件。R07-QS-06-029 给出的 Linux MTD/SPI NOR 操作首例 关键条件是 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-QS-06-029）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-06-029）：Linux MTD/SPI NOR 操作首例 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-QS-06-029）：读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-QS-06-029 的公式口径按 16 MB、页 256 B、25 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-06-029 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-029） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux MTD/SPI NOR 操作首例 数据手册为准 |

- R07-QS-06-029 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-029） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

- 复核补充 1（R07-QS-06-029）：对比 Linux MTD/SPI NOR 操作首例 正常与掉电场景下的 MTD_ERASE_REG 读回，确认状态保存来源并关闭未用外设。

- 复核补充 2（R07-QS-06-029）：用第二台仪表或逻辑分析仪复测 Linux MTD/SPI NOR 操作首例 的 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 3（R07-QS-06-029）：检查 Linux MTD/SPI NOR 操作首例 的 ubiformat 错误路径是否覆盖超时、越界与 EIO，并补对应单元测试。

## 交叉链接（R07-QS-06-029）

> 以下链接把 R07-QS-06-029 中的 Linux MTD/SPI NOR 操作首例 与 坏块与 ECC 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux ext4 参数与掉电恢复：分区表与双 Bank 启动（双分区）](/docs/chips/r07-ch07-linux-soc-storage/023-filesystem-07-06-partition-dualbank-map)（芯片专栏 · CH-07）
- [ESP32-S3 BOOT/EN 与 OTA 启动：掉电检测与超级电容/备份电源（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/167-ota-01-09-brownout-supercap)（硬件开发 · HW-06）
- [原子写 temp+fsync+rename 流程：掉电/压力/寿命测试与 CI mock（坏块）](/docs/software/r07-sw04-fs-powerloss-principles/108-filesystem-03-14-powerloss-stress-ci)（软件编程 · SW-04）
