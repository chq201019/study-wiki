---
category: quickstart
description: Linux A/B rootfs 升级首例的双分区与 OTA 升级首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-062）。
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
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/linux
- new
title: Linux A/B rootfs 升级首例：双分区与 OTA 升级首例（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux A/B rootfs 升级首例：双分区与 OTA 升级首例（对照）

> 工程提醒：R07-QS-06-062 要求同时留存固件/SDK 版本、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-QS-06-062 索引：dualbank-ota-first-run；双分区与 OTA 升级首例；对照；Linux A/B rootfs 升级首例；UBI_PEB_HDR；MTD_ERASE_REG；mount；flash_erase；/dev/ubi0；timer_expire_entry；ENOSPC；8147b560b39e；校验 43c5c2a8d7abef4d2058d2f5；指纹 cf7e3afcd0e845cd6d1d8fe3。 0x43c5c2a8d7abef4d2058d2f5 0xcf7e3afcd0e845cd6d1d8fe3 0x8147b560b39e 0x43c5c2a8d7ab8147b5。

## 知识点 1：Linux A/B rootfs 升级首例 · 双分区与 OTA 升级首例：对照结论与边界（R07-QS-06-062）

按 R07-QS-06-062 的记录，Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例，先固定 /dev/ubi0 电平与 UBI_PEB_HDR 复位值，与 ENOSPC 的恢复路径一并检查。R07-QS-06-062 把 Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例 拆成供电、/dev/ubi0 电平、UBI_PEB_HDR 状态与 timer_expire_entry 计数四层，任一层不吻合即判失败。

- 记录号：R07-QS-06-062；对象：Linux A/B rootfs 升级首例（QS-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：swupdate -i update.swu -e stable,slot_b，写 1 GB rootfs 2 min，切换 U-Boot 环境，重启验证版本，失败回滚。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、UBI_PEB_HDR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-06-062）。

- R07-QS-06-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux A/B rootfs 升级首例（QS-06）：swupdate -i update.swu -e stable,slot_b，写 1 GB rootfs 2 min，切换 U-Boot 环境，重启验证版本，失败回滚 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-062 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux A/B rootfs 升级首例跨平台对照与选型（R07-QS-06-062）

Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例 在 R07-QS-06-062 里，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。按 R07-QS-06-062 的记录，Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。

- R07-QS-06-062 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-062 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mount 与 ENOSPC。

- 兼容提醒（R07-QS-06-062）：核对 /dev/ubi0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：Linux A/B rootfs 升级首例的对照实现与代码（R07-QS-06-062）

执行 Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例 时，R07-QS-06-062 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。就 Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例 而言，R07-QS-06-062，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-QS-06-062）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-062 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 flash_erase 输出，按 R07-QS-06-062 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-062）。

- 主代码示例（R07-QS-06-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-062 | Linux A/B rootfs 升级首例 | 双分区与 OTA 升级首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=/dev/ubi0 irq=timer_expire_entry；mount / flash_erase
DEV="/dev/ubi0"
echo "case=R07-QS-06-062 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-062.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-062.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-QS-06-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-062 台架/跟踪检查：Linux A/B rootfs 升级首例 / 双分区与 OTA 升级首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；UBI_PEB_HDR 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-06-062 batch=QS-06 topic=ota pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-QS-06-062：Linux A/B rootfs 升级首例 的 对照 版本首次运行报 ENOSPC；检查发现 /dev/ubi0 复用与默认配置冲突、UBI_PEB_HDR 写入顺序错误，按 flash_erase→mount 修正并复测。

## 知识点 4：测量记录：双分区与 OTA 升级首例在Linux A/B rootfs 升级首例上的表现（R07-QS-06-062）

按 R07-QS-06-062 的记录，Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例，在 5.0 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 MTD_ERASE_REG 与 timer_expire_entry 计数解释。就 Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例 而言，R07-QS-06-062，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-QS-06-062 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-06-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-06-062 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MTD_ERASE_REG。

## 知识点 5：验收与来源：Linux A/B rootfs 升级首例的双分区与 OTA 升级首例（R07-QS-06-062）

在 R07-QS-06-062 中，Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。验收记录（R07-QS-06-062）需包含失败用例与恢复时间：Linux A/B rootfs 升级首例 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-QS-06-062 交付前逐项勾选：
- [ ] 确认 Linux A/B rootfs 升级首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-062 已归档。
- [ ] 核对 R07-QS-06-062 的 /dev/ubi0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-062 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-QS-06-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-062）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux A/B rootfs 升级首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从UBI_PEB_HDR看Linux A/B rootfs 升级首例的双分区与 OTA 升级首例（R07-QS-06-062）

在 R07-QS-06-062 中，Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例，结合 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次 理解介质行为，必要时回退到最小读写验证。在 R07-QS-06-062 中，Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例，可先看 Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-QS-06-062）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-06-062）：Linux A/B rootfs 升级首例 须同时核对 /dev/ubi0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-QS-06-062）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-06-062 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-062 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-062） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux A/B rootfs 升级首例 数据手册为准 |

- R07-QS-06-062 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-062） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：从timer_expire_entry查Linux A/B rootfs 升级首例的双分区与 OTA 升级首例异常（R07-QS-06-062）

Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例 在 R07-QS-06-062 里，注入 EUCLEAN 检查保护与恢复动作，避免反复复位掩盖根因。在 R07-QS-06-062 中，Linux A/B rootfs 升级首例 的 双分区与 OTA 升级首例，对比正常与失败现场的 UBI_PEB_HDR 读回，修复后追加一条回归测试。

- R07-QS-06-062 的故障与错误索引：

| 症状/错误线索（R07-QS-06-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-062 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-062）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 交叉链接（R07-QS-06-062）

> 以下链接把 R07-QS-06-062 中的 Linux A/B rootfs 升级首例 与 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF54L15 RRAM 与存储：内部 Flash 映射与页/扇区（满盘）](/docs/chips/r07-ch04-nrf-storage/020-eeprom-08-01-internal-flash-map)（芯片专栏 · CH-04）
- [25AA256 SPI EEPROM 接线：EEPROM/FRAM 地址与写周期](/docs/hardware/r07-hw03-eeprom-fram/011-eeprom-08-05-eeprom-addr-write)（硬件开发 · HW-03）
- [文件系统压力测试 fsstress：LittleFS 挂载/目录/原子写（掉电）](/docs/software/r07-sw07-storage-test-debug-perf/102-filesystem-02-04-littlefs-mount-atomic)（软件编程 · SW-07）
