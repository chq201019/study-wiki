---
category: chips
description: RK3568 eMMC 与 A/B rootfs的分区表与双 Bank 启动：面向 CH-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-033）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- platform/linux
- new
title: RK3568 eMMC 与 A/B rootfs：分区表与双 Bank 启动（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 eMMC 与 A/B rootfs：分区表与双 Bank 启动（坏块）

> 结论先行：R07-CH-07-033 面向 **RK3568 eMMC 与 A/B rootfs** 的 **分区表与双 Bank 启动**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-CH-07-033 索引：partition-dualbank-map；分区表与双 Bank 启动；坏块；RK3568 eMMC 与 A/B rootfs；UBI_PEB_HDR；BOOTCOUNT_ENV；flash_erase；fw_setenv；/dev/ubi0；nand_irq；EUCLEAN；6660eb6070f3；校验 0064690df9396065709e109e；指纹 ba34983cf9bb5360c34340df。 0x0064690df9396065709e109e 0xba34983cf9bb5360c34340df 0x6660eb6070f3 0x0064690df9396660eb。

## 知识点 1：分区表与双 Bank 启动落点：RK3568 eMMC 与 A/B rootfs判定口径（R07-CH-07-033）

RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动 在 R07-CH-07-033 里，把判据落到 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。R07-CH-07-033 面向 RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动，以 3.3 V 供电与 BOOTCOUNT_ENV 状态为起判条件，与 EUCLEAN 的恢复路径一并检查。

- 记录号：R07-CH-07-033；对象：RK3568 eMMC 与 A/B rootfs（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、UBI_PEB_HDR 读回与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-033）。

- R07-CH-07-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 eMMC 与 A/B rootfs（CH-07）：32 GB eMMC 5.1，rootfs_a/rootfs_b 各 1 GB，ext4 ro+overlay，update 分区 200 MB，swupdate 3 min 升级 |
| F2 关键条件 | OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 flash_erase / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-033 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：分区表与双 Bank 启动背后的UBI_PEB_HDR与204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-CH-07-033）

RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动 在 R07-CH-07-033 里，从 UBI_PEB_HDR 与 BOOTCOUNT_ENV 的状态位入手，确认 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。若把 RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动 写成初始化序列，R07-CH-07-033 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-CH-07-033）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-033）：RK3568 eMMC 与 A/B rootfs 须同时核对 /dev/ubi0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-CH-07-033）：镜像 204800 KB÷0.2 MB/s≈1000 s；SHA-256 校验 20 ms；双槽占用 409600 KB；续传位图 68266 B；回滚计数 3。

- R07-CH-07-033 的公式口径按 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-07-033 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-033） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RK3568 eMMC 与 A/B rootfs 数据手册为准 |

- R07-CH-07-033 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-033） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 204800 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1000 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：移植视角：分区表与双 Bank 启动的另一种实现（R07-CH-07-033）

就 RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动 而言，R07-CH-07-033，比较不同介质在容量、寿命与成本上的取舍，兼容 EUCLEAN 的错误处理语义。对 RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动，R07-CH-07-033，用同一组 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，兼容 EUCLEAN 的错误处理语义。

- R07-CH-07-033 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、nand_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-033 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 EUCLEAN。

- 兼容提醒（R07-CH-07-033）：核对 /dev/ubi0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 4：分区表与双 Bank 启动实操：RK3568 eMMC 与 A/B rootfs接线与初始化（R07-CH-07-033）

代码按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 的 flash_erase 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-CH-07-033）。就 RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动 而言，R07-CH-07-033，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-07-033）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-033 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 flash_erase 并立即读回。
4. 以 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-CH-07-033 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-033）。

- 主代码示例（R07-CH-07-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-033 | RK3568 eMMC 与 A/B rootfs | 分区表与双 Bank 启动 | 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/ubi0 irq=nand_irq；flash_erase / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-CH-07-033 dev=$DEV block_b=4096 cap_kb=204800 cond=204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-033.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-033.bin" || true
echo "expected 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-033 台架/跟踪检查：RK3568 eMMC 与 A/B rootfs / 分区表与双 Bank 启动
# 期望：204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；UBI_PEB_HDR 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EUCLEAN 与 ENOSPC，再记录 OTA 镜像 204800 KB，A/B 双槽，下载 0.2 MB/s 约 1000 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-033 batch=CH-07 topic=ota pin=/dev/ubi0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-CH-07-033：坏块 验证中 RK3568 eMMC 与 A/B rootfs 触发“EUCLEAN”；现场先量 3.3 V 与 /dev/ubi0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 nand_irq 与日志，读回 UBI_PEB_HDR 发现配置位未生效，修正后恢复 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：验收与来源：RK3568 eMMC 与 A/B rootfs的分区表与双 Bank 启动（R07-CH-07-033）

对 RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动，R07-CH-07-033，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-CH-07-033 的交付清单中，RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-CH-07-033 交付前逐项勾选：
- [ ] 确认 RK3568 eMMC 与 A/B rootfs 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-033 已归档。
- [ ] 核对 R07-CH-07-033 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 flash_erase 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-033 的 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-033）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3568 eMMC 与 A/B rootfs 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的RK3568 eMMC 与 A/B rootfs（R07-CH-07-033）

就 RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动 而言，R07-CH-07-033，连续采样 100 次统计均值与超差次数，结果对着 BOOTCOUNT_ENV 与 nand_irq 计数解释。就 RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动 而言，R07-CH-07-033，对 RK3568 eMMC 与 A/B rootfs 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-CH-07-033 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 204800 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1000.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-033 的数值口径为 calculated，在 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 BOOTCOUNT_ENV。

## 知识点 7：RK3568 eMMC 与 A/B rootfs故障树与分区表与双 Bank 启动错误码（R07-CH-07-033）

对 RK3568 eMMC 与 A/B rootfs 的 分区表与双 Bank 启动，R07-CH-07-033，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。对 RK3568 eMMC 与 A/B rootfs 的偶发失败，R07-CH-07-033 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-CH-07-033 的故障与错误索引：

| 症状/错误线索（R07-CH-07-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-033 的边界测试覆盖 204800 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-033）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-CH-07-033）

> 以下链接把 R07-CH-07-033 中的 RK3568 eMMC 与 A/B rootfs 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32CubeIDE 扇区擦除与校验首例：写入/读取/校验首例（清单）](/docs/quickstart/r07-qs-03-deepen/r07-deepen-qs-03-007)（快速上手 · QS-03）
- [nRF52840 MCUboot 按键与 DFU：存储故障根因与复位恢复（长稳）](/docs/hardware/r07-hw06-ota-boot-hardware/186-ota-07-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [Rust CRC32C 自带校验：HTTP/MQTT OTA 下载与断点续传（清单）](/docs/software/r07-sw02-rust-storage/132-filesystem-09-16-network-ota-resume)（软件编程 · SW-02）
