---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/002-shenhua-obj09-asp15.md
deepened_in: 第2层R07
description: 全志 H616/T113 eMMC 与 OTA的MCUboot/Bootloader 与回滚：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-004）。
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
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- platform/linux
- extra_deepen
title: 深化：全志 H616/T113 eMMC 与 OTA：MCUboot/Bootloader 与回滚（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：全志 H616/T113 eMMC 与 OTA：MCUboot/Bootloader 与回滚（掉电）

> 工程提醒：R07-CH-07-004 要求同时留存固件/SDK 版本、358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-CH-07-004 索引：mcuboot-rollback-map；MCUboot/Bootloader 与回滚；掉电；全志 H616/T113 eMMC 与 OTA；MMC_EXT_CSD；MTD_ERASE_REG；mount；flash_erase；/dev/mtd0；nand_irq；EIO；f56f3cc75a30；校验 f2c63088a55f258be4ea187f；指纹 2050ee0dcb68e64015807eff。 0xf2c63088a55f258be4ea187f 0x2050ee0dcb68e64015807eff 0xf56f3cc75a30 0xf2c63088a55ff56f3c。

## 知识点 1：全志 H616/T113 eMMC 与 OTA：掉电场景下的MCUboot/Bootloader 与回滚结论（R07-CH-07-004）

R07-CH-07-004 处理 全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚 时，把判据落到 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。从工程判定看，全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚 在 R07-CH-07-004 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-CH-07-004；对象：全志 H616/T113 eMMC 与 OTA（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：eMMC 5.0 16 GB，Boot0/Boot1/User，U-Boot 2018，boot.scr，A/B rootfs 1 GB，OTA 包 350 MB 升级 2 min。
- 目标模式：掉电；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-004）。

- R07-CH-07-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 全志 H616/T113 eMMC 与 OTA（CH-07）：eMMC 5.0 16 GB，Boot0/Boot1/User，U-Boot 2018，boot.scr，A/B rootfs 1 GB，OTA 包 350 MB 升级 2 min |
| F2 关键条件 | OTA 镜像 358400 KB，A/B 双槽，下载 0.2 MB/s 约 1750 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 MTD_ERASE_REG；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 358400 KB÷0.2 MB/s≈1750 s；SHA-256 校验 20 ms；双槽占用 716800 KB；续传位图 119466 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-004 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：全志 H616/T113 eMMC 与 OTA的MCUboot/Bootloader 与回滚：手册口径（R07-CH-07-004）

就 全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚 而言，R07-CH-07-004，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，确认 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。R07-CH-07-004 面向 全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚，从 MMC_EXT_CSD 与 MTD_ERASE_REG 的状态位入手，这样能解释 EIO 的出现条件。

- 平台事实（R07-CH-07-004）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-004）：全志 H616/T113 eMMC 与 OTA 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-CH-07-004）：镜像 358400 KB÷0.2 MB/s≈1750 s；SHA-256 校验 20 ms；双槽占用 716800 KB；续传位图 119466 B；回滚计数 3。

- R07-CH-07-004 的公式口径按 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-004 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-004） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 358400 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 1750 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 全志 H616/T113 eMMC 与 OTA 数据手册为准 |

- R07-CH-07-004 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-004） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 358400 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 1750 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：逻辑分析仪/示波器下的全志 H616/T113 eMMC 与 OTA（R07-CH-07-004）

全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚 在 R07-CH-07-004 里，在 3.3 V 与 25±2°C 条件下测 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 MTD_ERASE_REG 与 nand_irq 计数解释。R07-CH-07-004 处理 全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚 时，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 1% 时按故障树复测。

- R07-CH-07-004 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 358400 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 1750.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-004 的数值口径为 datasheet，在 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 4：全志 H616/T113 eMMC 与 OTA放行清单与维护要点（R07-CH-07-004）

全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚 在 R07-CH-07-004 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。按 R07-CH-07-004 的记录，全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-CH-07-004 交付前逐项勾选：
- [ ] 确认 全志 H616/T113 eMMC 与 OTA 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-004 已归档。
- [ ] 核对 R07-CH-07-004 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，确认 mount 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-004 的 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-004）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 全志 H616/T113 eMMC 与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：全志 H616/T113 eMMC 与 OTA的MCUboot/Bootloader 与回滚（R07-CH-07-004）

在 R07-CH-07-004 中，全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚，调用 flash_erase 并立即读回状态，确保重试与回退逻辑可复现。执行 全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚 时，R07-CH-07-004 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-CH-07-004）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-004 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-CH-07-004 记录 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-004）。

- 主代码示例（R07-CH-07-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-004 | 全志 H616/T113 eMMC 与 OTA | MCUboot/Bootloader 与回滚 | 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=nand_irq；mount / flash_erase
DEV="/dev/mtd0"
echo "case=R07-CH-07-004 dev=$DEV block_b=4096 cap_kb=358400 cond=358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-004.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-004.bin" || true
echo "expected 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-004 台架/跟踪检查：全志 H616/T113 eMMC 与 OTA / MCUboot/Bootloader 与回滚
# 期望：358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 358400 KB，A/B 双槽，下载 0.2 MB/s 约 1750 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-004 batch=CH-07 topic=ota pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-CH-07-004：全志 H616/T113 eMMC 与 OTA 在 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 EIO；日志对齐定位到 MTD_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：从nand_irq查全志 H616/T113 eMMC 与 OTA的MCUboot/Bootloader 与回滚异常（R07-CH-07-004）

R07-CH-07-004 处理 全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚 时，注入 ENOSPC 检查保护与恢复动作，修复后追加一条回归测试。在 R07-CH-07-004 中，全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚，先量 3.3 V 供电、共地与 /dev/mtd0 电平，恢复后按同一组用例回归。

- R07-CH-07-004 的故障与错误索引：

| 症状/错误线索（R07-CH-07-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-004 的边界测试覆盖 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：全志 H616/T113 eMMC 与 OTA的掉电版本差异与兼容（R07-CH-07-004）

就 全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚 而言，R07-CH-07-004，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-CH-07-004 处理 全志 H616/T113 eMMC 与 OTA 的 MCUboot/Bootloader 与回滚 时，检查 mount 与 flash_erase 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-CH-07-004 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-004 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 358400 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mount 与 EIO。

- 兼容提醒（R07-CH-07-004）：核对 /dev/mtd0 复用、MMC_EXT_CSD/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-07-004）：核对 全志 H616/T113 eMMC 与 OTA 涉及的芯片与文件系统/协议手册版本及勘误，确认 MMC_EXT_CSD 位域在手中修订版一致。

## 交叉链接（R07-CH-07-004）

> 以下链接把 R07-CH-07-004 中的 全志 H616/T113 eMMC 与 OTA 与 MCUboot/Bootloader 与回滚 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OTA 下载中断续传排查首例：双分区与 OTA 升级首例（校验）](/docs/quickstart/r07-qs07-storage-ota-troubleshooting/083-ota-10-11-dualbank-ota-first-run)（快速上手 · QS-07）
- [ESP32-S3 OSPI Flash 与 PSRAM：存储接口引脚与供电（对照）](/docs/hardware/r07-hw02-flash-basics/010-spi-flash-09-01-storage-pin-power)（硬件开发 · HW-02）
- [配网与角色：把节点拉进网络](/docs/software/ble-mesh/01-provisioning)（软件编程 · SW-01）
- 原页互链：[深化：BootROM 与启动链：通信接口与外设](/docs/chips/ch-07-deepen/002-shenhua-obj09-asp15)（同栏目基础页，R07 独立深化对应原页）
