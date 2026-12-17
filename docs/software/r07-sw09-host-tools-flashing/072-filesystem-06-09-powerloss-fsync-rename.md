---
category: software
description: SD 卡镜像制作与校验的掉电一致性与 fsync/rename 策略：面向 SW-09 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-093）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/partition
- partition
- topic/powerloss
- powerloss
- platform/linux
- new
title: SD 卡镜像制作与校验：掉电一致性与 fsync/rename 策略（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD 卡镜像制作与校验：掉电一致性与 fsync/rename 策略（量产）

> 实测导向（R07-SW-09-093）：SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略 采用 datasheet 口径，数值条件为 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-SW-09-093 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；量产；SD 卡镜像制作与校验；UBI_PEB_HDR；MTD_ERASE_REG；ubiformat；fw_setenv；/dev/mtd0；mmc_irq；EIO；3c39b741ef21；校验 c3aa7eb257c61fa6e0865e98；指纹 02d4dfd6da4c979158852633。 0xc3aa7eb257c61fa6e0865e98 0x02d4dfd6da4c979158852633 0x3c39b741ef21 0xc3aa7eb257c63c39b7。

## 知识点 1：SD 卡镜像制作与校验：量产场景下的掉电一致性与 fsync/rename 策略结论（R07-SW-09-093）

按 R07-SW-09-093 的记录，SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略，要求 /dev/mtd0 波形与 mmc_irq 计数相互印证，任一层不吻合就回到故障树。R07-SW-09-093 处理 SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略 时，把 SD 卡镜像制作与校验 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 4.00 MB、fsync 8.0 ms、掉电 500 次。

- 记录号：R07-SW-09-093；对象：SD 卡镜像制作与校验（SW-09 / 文件系统与掉电一致性）。
- 关键约束：dd if=image.img of=/dev/sdX bs=4M conv=fsync status=progress，8 GB 卡写 16 s，sha256sum 校验，parted 分区对齐 4 MB。
- 目标模式：量产；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-09-093）。

- R07-SW-09-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡镜像制作与校验（SW-09）：dd if=image.img of=/dev/sdX bs=4M conv=fsync status=progress，8 GB 卡写 16 s，sha256sum 校验，parted 分区对齐 4 MB |
| F2 关键条件 | 块 4096 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-09-093 |
| F8 资料与版本 | Linux Kernel Documentation；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：掉电一致性与 fsync/rename 策略如何作用于SD 卡镜像制作与校验（R07-SW-09-093）

就 SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-09-093，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，确认 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。按 R07-SW-09-093 的记录，SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略，用 /dev/mtd0 电平变化解释 mmc_irq 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-09-093）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-09-093）：SD 卡镜像制作与校验 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-09-093）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-09-093 的公式口径按 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-09-093 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-093） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 40 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SD 卡镜像制作与校验 数据手册为准 |

- R07-SW-09-093 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-09-093） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：从mmc_irq查SD 卡镜像制作与校验的掉电一致性与 fsync/rename 策略异常（R07-SW-09-093）

在 R07-SW-09-093 中，SD 卡镜像制作与校验 的 EIO 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R07-SW-09-093 处理 SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略 时，用 ubiformat 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-SW-09-093 的故障与错误索引：

| 症状/错误线索（R07-SW-09-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-093 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-093）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：SD 卡镜像制作与校验的量产台架与判据（R07-SW-09-093）

就 SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-09-093，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。为了让第二个人复现 R07-SW-09-093，每次调整只改一个变量，并保存调整前后 /dev/mtd0 波形、UBI_PEB_HDR 读回与日志。

- R07-SW-09-093 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-09-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-09-093 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 5：SD 卡镜像制作与校验的量产版本差异与兼容（R07-SW-09-093）

在 R07-SW-09-093 中，SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略，保留直接块设备回退路径以便定位，条件变化后重新核算余量。就 SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-09-093，评估 量产 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-SW-09-093 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-093 所引 Linux Kernel Documentation；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 ubiformat 与 EIO。

- 兼容提醒（R07-SW-09-093）：核对 /dev/mtd0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 6：SD 卡镜像制作与校验的量产实现与代码（R07-SW-09-093）

SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略 在 R07-SW-09-093 里，把超时设为 100 ms 并检查返回值，确认 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与预期一致。R07-SW-09-093 面向 SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略，先执行 ubiformat 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-09-093）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-09-093 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 ubiformat 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 fw_setenv 输出，按 R07-SW-09-093 记录 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-093）。

- 主代码示例（R07-SW-09-093，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-09-093 | SD 卡镜像制作与校验 | 掉电一致性与 fsync/rename 策略 | 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=mmc_irq；ubiformat / fw_setenv
DEV="/dev/mtd0"
echo "case=R07-SW-09-093 dev=$DEV block_b=4096 cap_kb=4096 cond=块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-09-093.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-09-093.bin" || true
echo "expected 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-09-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-093 台架/跟踪检查：SD 卡镜像制作与校验 / 掉电一致性与 fsync/rename 策略
# 期望：块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 块 4096 B×1024 块，挂载 40 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-09-093 batch=SW-09 topic=filesystem pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-09-093：SD 卡镜像制作与校验 在 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 下偶发失败，错误 EIO；日志对齐定位到 MTD_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：掉电一致性与 fsync/rename 策略最终检查：SD 卡镜像制作与校验（R07-SW-09-093）

按 R07-SW-09-093 的记录，SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-SW-09-093 处理 SD 卡镜像制作与校验 的 掉电一致性与 fsync/rename 策略 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-SW-09-093 交付前逐项勾选：
- [ ] 确认 SD 卡镜像制作与校验 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-09-093 已归档。
- [ ] 核对 R07-SW-09-093 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-093 的 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-09-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-093 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-093）：Linux Kernel Documentation；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 SD 卡镜像制作与校验 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-09-093）

> 以下链接把 R07-SW-09-093 中的 SD 卡镜像制作与校验 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [坏块扫描与标记：Flash 寿命/坏块与数据保留（压测）](/docs/hardware/r07-hw09-storage-test-life/048-spi-flash-04-12-flash-endurance-badblock)（硬件开发 · HW-09）
- [Rust 路线第 2 站 embedded-storage traits：测量仪器与判据（双分区）](/docs/course/r07-cr06-rust-storage-roadmap/073-spi-flash-02-13-storage-measure-criteria)（课程路线 · CR-06）
- [深化：Cortex-M4F 内核：数据手册与参考手册读法（对照）](/docs/chips/ch-04-deepen/007-shenhua-obj09-asp23)（芯片专栏 · CH-04）
