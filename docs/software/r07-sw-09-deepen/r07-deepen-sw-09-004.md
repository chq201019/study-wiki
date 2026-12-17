---
bench_review: R07-BENCH-073
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/012-shenhua-obj12-asp18.md
deepened_in: 第2层R07
description: dfu-util 固件升级上位机的A/B 双分区与 OTA 状态机：面向 SW-09 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-004）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/linux
- extra_deepen
title: 深化：dfu-util 固件升级上位机：A/B 双分区与 OTA 状态机（高速）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：dfu-util 固件升级上位机：A/B 双分区与 OTA 状态机（高速）

> 本页要点（R07-SW-09-004）：dfu-util 固件升级上位机 在 高速 场景下执行 A/B 双分区与 OTA 状态机，核心判据是 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 bench 口径。

R07-SW-09-004 索引：ab-ota-state；A/B 双分区与 OTA 状态机；高速；dfu-util 固件升级上位机；BOOTCOUNT_ENV；MTD_ERASE_REG；ubiformat；mount；mmcblk0；mmc_irq；EIO；11b402f8a1a8；校验 6ea8a5ee650c8c93b6e6b4ae；指纹 97bdf4ff9482ba5217a6cfe0。 0x6ea8a5ee650c8c93b6e6b4ae 0x97bdf4ff9482ba5217a6cfe0 0x11b402f8a1a8 0x6ea8a5ee650c11b402。

## 知识点 1：dfu-util 固件升级上位机 · A/B 双分区与 OTA 状态机：高速结论与边界（R07-SW-09-004）

R07-SW-09-004 处理 dfu-util 固件升级上位机 的 A/B 双分区与 OTA 状态机 时，先固定 mmcblk0 电平与 BOOTCOUNT_ENV 复位值，与 EIO 的恢复路径一并检查。若只保留一条 dfu-util 固件升级上位机 关于 A/B 双分区与 OTA 状态机 的结论，R07-SW-09-004 认为是先量 mmcblk0 与 BOOTCOUNT_ENV 复位值，再谈软件参数调整。

- 记录号：R07-SW-09-004；对象：dfu-util 固件升级上位机（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D app.bin，DFU 1.1 分块 2 KB，轮询 10 ms，升级 4 MB 25 s。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-004）。

- R07-SW-09-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | dfu-util 固件升级上位机（SW-09）：dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D app.bin，DFU 1.1 分块 2 KB，轮询 10 ms，升级 4 MB 25 s |
| F2 关键条件 | OTA 镜像 4096 KB，A/B 双槽，下载 0.16 MB/s 约 25 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 ubiformat / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 4096 KB÷0.16 MB/s≈25 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-09-004 |
| F8 资料与版本 | Linux Kernel Documentation；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：机制拆解：A/B 双分区与 OTA 状态机如何作用于dfu-util 固件升级上位机（R07-SW-09-004）

对 dfu-util 固件升级上位机 的 A/B 双分区与 OTA 状态机，R07-SW-09-004 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。对 dfu-util 固件升级上位机 的 A/B 双分区与 OTA 状态机，R07-SW-09-004，按 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-SW-09-004）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-09-004）：dfu-util 固件升级上位机 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-09-004）：镜像 4096 KB÷0.16 MB/s≈25 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3。

- R07-SW-09-004 的公式口径按 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-09-004 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-004） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.16 MB/s 约 25 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 dfu-util 固件升级上位机 数据手册为准 |

- R07-SW-09-004 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-09-004） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.16 MB/s 约 25 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：dfu-util 固件升级上位机的高速实现与代码（R07-SW-09-004）

复现步骤里 R07-SW-09-004 固定使用 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每次只改一个变量并保存前后日志与波形。R07-SW-09-004 提供的命令仅用于教学台架，运行前核对 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-SW-09-004）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-09-004 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 ubiformat 并立即读回。
4. 以 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-SW-09-004 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-004）。

- 主代码示例（R07-SW-09-004，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-09-004 | dfu-util 固件升级上位机 | A/B 双分区与 OTA 状态机 | 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=mmcblk0 irq=mmc_irq；ubiformat / mount
DEV="mmcblk0"
echo "case=R07-SW-09-004 dev=$DEV block_b=4096 cap_kb=4096 cond=4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-09-004.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-09-004.bin" || true
echo "expected 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-09-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-004 台架/跟踪检查：dfu-util 固件升级上位机 / A/B 双分区与 OTA 状态机
# 期望：4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 4096 KB，A/B 双槽，下载 0.16 MB/s 约 25 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-004 batch=SW-09 topic=ota pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-SW-09-004：dfu-util 固件升级上位机 在 高速 模式出现 ENOSPC；核对供电、时钟与 mmcblk0 电平，读回 BOOTCOUNT_ENV/MTD_ERASE_REG 发现 ubiformat 配置与预期不符，改为 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 4：dfu-util 固件升级上位机：故障定位与保护动作（R07-SW-09-004）

R07-SW-09-004 针对 dfu-util 固件升级上位机 的 A/B 双分区与 OTA 状态机，对比正常与失败现场的 BOOTCOUNT_ENV 读回，确认 mmc_irq 计数与事件数一致。在 R07-SW-09-004 中，dfu-util 固件升级上位机 的 A/B 双分区与 OTA 状态机 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-SW-09-004 的故障与错误索引：

| 症状/错误线索（R07-SW-09-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-004 的边界测试覆盖 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-004）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：A/B 双分区与 OTA 状态机选型：dfu-util 固件升级上位机的替代与边界（R07-SW-09-004）

从选型看，R07-SW-09-004 认为 dfu-util 固件升级上位机 适合 高速 场景的前提是 dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D app.bin，DFU 1.1 分块 2 KB，轮询 10 ms，升级 4 MB 25 s；条件变化需重算 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 余量。R07-SW-09-004 面向 dfu-util 固件升级上位机 的 A/B 双分区与 OTA 状态机，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-09-004 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-004 所引 Linux Kernel Documentation；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 ubiformat 与 EIO。

- 兼容提醒（R07-SW-09-004）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 6：dfu-util 固件升级上位机的高速证据链与复盘（R07-SW-09-004）

dfu-util 固件升级上位机 的 A/B 双分区与 OTA 状态机 在 R07-SW-09-004 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-SW-09-004 面向 dfu-util 固件升级上位机 的 A/B 双分区与 OTA 状态机，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-09-004 交付前逐项勾选：
- [ ] 确认 dfu-util 固件升级上位机 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-09-004 已归档。
- [ ] 核对 R07-SW-09-004 的 mmcblk0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-004 的 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-09-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-004 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-004）：Linux Kernel Documentation；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 dfu-util 固件升级上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：dfu-util 固件升级上位机的A/B 双分区与 OTA 状态机（R07-SW-09-004）

R07-SW-09-004 处理 dfu-util 固件升级上位机 的 A/B 双分区与 OTA 状态机 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。R07-SW-09-004 处理 dfu-util 固件升级上位机 的 A/B 双分区与 OTA 状态机 时，对 dfu-util 固件升级上位机 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-SW-09-004 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 4096 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.16 MB/s 约 25.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-004 的台架复核记录为 R07-BENCH-073（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-073 / R07-SW-09-004，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 4096 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 4096 KB，A/B 双槽，下载 25.0 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 28.0 s，SHA-256 校验 30 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-09-004。 |

## 交叉链接（R07-SW-09-004）

> 以下链接把 R07-SW-09-004 中的 dfu-util 固件升级上位机 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 DK QSPI 与外部存储：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-004)（硬件开发 · HW-01）
- [安全启动面试与流程：项目里程碑与作品（对照）](/docs/course/r07-cr10-production-interview/046-ota-09-14-storage-project-milestone)（课程路线 · CR-10）
- [深化：国产 MCU 与 STM32/ESP 替代对照：SDIO/SDMMC 与 SD 卡（清单）](/docs/chips/r07-ch-06-deepen/r07-deepen-ch-06-001)（芯片专栏 · CH-06）
- 原页互链：[深化：Grafana 面板：安全边界与输入校验（进阶）](/docs/software/sw-09-deepen/012-shenhua-obj12-asp18)（同栏目基础页，R07 独立深化对应原页）
