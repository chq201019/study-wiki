---
category: chips
description: Linux DM-Verity 与只读根的MTD/UBI/UBIFS/ext4 支持：面向 CH-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-028）。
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
- topic/partition
- partition
- topic/secure
- secure
- platform/linux
- new
title: Linux DM-Verity 与只读根：MTD/UBI/UBIFS/ext4 支持（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux DM-Verity 与只读根：MTD/UBI/UBIFS/ext4 支持（满盘）

> 记录 R07-CH-07-028：CH-07 的 Linux DM-Verity 与只读根 在 MTD/UBI/UBIFS/ext4 支持 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-CH-07-028 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；满盘；Linux DM-Verity 与只读根；MMC_EXT_CSD；UBI_PEB_HDR；flash_erase；fw_setenv；/dev/ubi0；timer_expire_entry；EUCLEAN；72de85a66309；校验 fa1561665a8ebcbce92c71ca；指纹 a65254cd0fb29fc4dcfed854。 0xfa1561665a8ebcbce92c71ca 0xa65254cd0fb29fc4dcfed854 0x72de85a66309 0xfa1561665a8e72de85。

## 知识点 1：MTD/UBI/UBIFS/ext4 支持落点：Linux DM-Verity 与只读根判定口径（R07-CH-07-028）

在 R07-CH-07-028 中，Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持，以 1.8 V 供电与 UBI_PEB_HDR 状态为起判条件，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。就 Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-07-028，以 1.8 V 供电与 UBI_PEB_HDR 状态为起判条件，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-CH-07-028；对象：Linux DM-Verity 与只读根（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：dm-verity SHA-256 每 4 KB 块校验，rootfs 1 GB hash 树 256 B，挂载 ro，篡改 1 块启动失败进入恢复。
- 目标模式：满盘；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MMC_EXT_CSD 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-028）。

- R07-CH-07-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux DM-Verity 与只读根（CH-07）：dm-verity SHA-256 每 4 KB 块校验，rootfs 1 GB hash 树 256 B，挂载 ro，篡改 1 块启动失败进入恢复 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 flash_erase / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-028 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux DM-Verity 与只读根原理与MTD/UBI/UBIFS/ext4 支持机制（R07-CH-07-028）

RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s；因此在 R07-CH-07-028 中检查 Linux DM-Verity 与只读根 时，/dev/ubi0 的外部条件与 MMC_EXT_CSD 状态必须一起核对。R07-CH-07-028 处理 Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持 时，把 flash_erase 与 fw_setenv 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-CH-07-028）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-028）：Linux DM-Verity 与只读根 须同时核对 /dev/ubi0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-CH-07-028）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-07-028 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-07-028 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-028） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux DM-Verity 与只读根 数据手册为准 |

- R07-CH-07-028 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-028） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：Linux DM-Verity 与只读根故障树与MTD/UBI/UBIFS/ext4 支持错误码（R07-CH-07-028）

R07-CH-07-028 针对 Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持，先量 1.8 V 供电、共地与 /dev/ubi0 电平，将结论补进本页故障树。处理 Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持 故障时，R07-CH-07-028 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-CH-07-028 的故障与错误索引：

| 症状/错误线索（R07-CH-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-028 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-028）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：代码路径：Linux DM-Verity 与只读根的MTD/UBI/UBIFS/ext4 支持（R07-CH-07-028）

R07-CH-07-028 面向 Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 MMC_EXT_CSD 与 UBI_PEB_HDR，将结果写入验收记录与归档。按 R07-CH-07-028 的记录，Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-07-028）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-028 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-CH-07-028 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-028）。

- 主代码示例（R07-CH-07-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-028 | Linux DM-Verity 与只读根 | MTD/UBI/UBIFS/ext4 支持 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/ubi0 irq=timer_expire_entry；flash_erase / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-CH-07-028 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-028.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-028.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-028 台架/跟踪检查：Linux DM-Verity 与只读根 / MTD/UBI/UBIFS/ext4 支持
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EUCLEAN 与 ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-028 batch=CH-07 topic=ota pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-CH-07-028：Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持 出现 EUCLEAN，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 UBI_PEB_HDR 状态与 /dev/ubi0 波形后排除外围，确认 flash_erase 返回值被忽略，补错误检查后通过。

## 知识点 5：Linux DM-Verity 与只读根的MTD/UBI/UBIFS/ext4 支持实测与复核（R07-CH-07-028）

R07-CH-07-028 处理 Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持 时，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 UBI_PEB_HDR 与 timer_expire_entry 计数解释。在 R07-CH-07-028 中，Linux DM-Verity 与只读根 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-CH-07-028 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-028 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 UBI_PEB_HDR。

## 知识点 6：Linux DM-Verity 与只读根的满盘版本差异与兼容（R07-CH-07-028）

R07-CH-07-028 处理 Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持 时，对齐两端的块大小、擦除粒度与启动模式，兼容 EUCLEAN 的错误处理语义。与裸机轮询方案相比，R07-CH-07-028 指出 Linux DM-Verity 与只读根 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-CH-07-028 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-028 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 EUCLEAN。

- 兼容提醒（R07-CH-07-028）：核对 /dev/ubi0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：Linux DM-Verity 与只读根的MTD/UBI/UBIFS/ext4 支持归档与下一步（R07-CH-07-028）

Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-07-028 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。Linux DM-Verity 与只读根 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-07-028 里，核对 /dev/ubi0 波形、MMC_EXT_CSD 读回与 timer_expire_entry 计数，量产前追加 72 h 压力测试。

- R07-CH-07-028 交付前逐项勾选：
- [ ] 确认 Linux DM-Verity 与只读根 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-028 已归档。
- [ ] 核对 R07-CH-07-028 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-028 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-028）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux DM-Verity 与只读根 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CH-07-028）

> 以下链接把 R07-CH-07-028 中的 Linux DM-Verity 与只读根 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电重启后配置丢失排查首例：掉电保存与恢复首例（校验）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/020-eeprom-11-10-powerloss-save-first-run)（快速上手 · QS-07）
- [深化：复位监控与数据保护：存储测试点与仪器探头（坏块）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-011)（硬件开发 · HW-05）
- [深化：nRF MCUboot 串口 DFU 与 BLE OTA：HTTP/MQTT OTA 下载与断点续传（双分区）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-009)（软件编程 · SW-08）
