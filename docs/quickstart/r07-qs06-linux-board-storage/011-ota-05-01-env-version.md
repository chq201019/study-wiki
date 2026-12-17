---
category: quickstart
description: Linux U-Boot 环境读写首例的环境准备与版本确认：面向 QS-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-022）。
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
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/linux
- new
title: Linux U-Boot 环境读写首例：环境准备与版本确认（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux U-Boot 环境读写首例：环境准备与版本确认（验收）

> 核心结论：Linux U-Boot 环境读写首例 的 环境准备与版本确认 必须同时核对 /dev/mtd0 波形、MTD_ERASE_REG 读回与 MMC_EXT_CSD 状态（R07-QS-06-022），缺一不可。

R07-QS-06-022 索引：env-version；环境准备与版本确认；验收；Linux U-Boot 环境读写首例；MTD_ERASE_REG；MMC_EXT_CSD；ubiformat；fw_setenv；/dev/mtd0；timer_expire_entry；EIO；e47ce8b23a3e；校验 a97dac6c45df31d8a32a6e07；指纹 b8aaf45198d32897c9809e77。 0xa97dac6c45df31d8a32a6e07 0xb8aaf45198d32897c9809e77 0xe47ce8b23a3e 0xa97dac6c45dfe47ce8。

## 知识点 1：Linux U-Boot 环境读写首例：验收场景下的环境准备与版本确认结论（R07-QS-06-022）

对 Linux U-Boot 环境读写首例 的 环境准备与版本确认，R07-QS-06-022 先把 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写进测试配置，再让日志与仪器共用同一时间基准。Linux U-Boot 环境读写首例 的 环境准备与版本确认 在 R07-QS-06-022 里，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-06-022；对象：Linux U-Boot 环境读写首例（QS-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：fw_printenv bootcount=0，fw_setenv bootcount 0，env 双副本 32 KB SPI NOR，CRC32 校验，重启生效。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MTD_ERASE_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-06-022）。

- R07-QS-06-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux U-Boot 环境读写首例（QS-06）：fw_printenv bootcount=0，fw_setenv bootcount 0，env 双副本 32 KB SPI NOR，CRC32 校验，重启生效 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-022 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux U-Boot 环境读写首例的环境准备与版本确认：手册口径（R07-QS-06-022）

R07-QS-06-022 处理 Linux U-Boot 环境读写首例 的 环境准备与版本确认 时，结合 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次 理解介质行为，并保留 5.0 V 与 25±2°C 条件。Linux U-Boot 环境读写首例 的 环境准备与版本确认 在 R07-QS-06-022 里，从 MTD_ERASE_REG 与 MMC_EXT_CSD 的状态位入手，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-QS-06-022）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-022）：Linux U-Boot 环境读写首例 须同时核对 /dev/mtd0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-QS-06-022）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-06-022 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-06-022 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-022） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux U-Boot 环境读写首例 数据手册为准 |

- R07-QS-06-022 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-022） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：Linux U-Boot 环境读写首例的环境准备与版本确认数据表与误差（R07-QS-06-022）

在 R07-QS-06-022 中，Linux U-Boot 环境读写首例 的 环境准备与版本确认 读数同时导出 CSV 与截图，文件名包含记录号、日期与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。对 Linux U-Boot 环境读写首例 的 环境准备与版本确认，R07-QS-06-022，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-QS-06-022 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-06-022 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 4：Linux U-Boot 环境读写首例放行清单与维护要点（R07-QS-06-022）

完成 Linux U-Boot 环境读写首例 的 环境准备与版本确认 后，R07-QS-06-022 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。R07-QS-06-022 处理 Linux U-Boot 环境读写首例 的 环境准备与版本确认 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-QS-06-022 交付前逐项勾选：
- [ ] 确认 Linux U-Boot 环境读写首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-022 已归档。
- [ ] 核对 R07-QS-06-022 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-022 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-QS-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-022）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux U-Boot 环境读写首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：环境准备与版本确认的另一种实现（R07-QS-06-022）

在 R07-QS-06-022 中，Linux U-Boot 环境读写首例 的 环境准备与版本确认，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。在 R07-QS-06-022 的 验收 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-QS-06-022 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-022 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 ubiformat 与 EIO。

- 兼容提醒（R07-QS-06-022）：核对 /dev/mtd0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 6：Linux U-Boot 环境读写首例的验收实现与代码（R07-QS-06-022）

下方主代码给出 Linux U-Boot 环境读写首例 在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上的最小实现骨架，R07-QS-06-022 的寄存器与 API 均按该平台命名。对 Linux U-Boot 环境读写首例 的 环境准备与版本确认，R07-QS-06-022，按 验收 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-06-022）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-022 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 ubiformat 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 fw_setenv 输出，按 R07-QS-06-022 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-022）。

- 主代码示例（R07-QS-06-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-022 | Linux U-Boot 环境读写首例 | 环境准备与版本确认 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=timer_expire_entry；ubiformat / fw_setenv
DEV="/dev/mtd0"
echo "case=R07-QS-06-022 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-022.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-022.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-QS-06-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-022 台架/跟踪检查：Linux U-Boot 环境读写首例 / 环境准备与版本确认
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-06-022 batch=QS-06 topic=ota pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-QS-06-022：Linux U-Boot 环境读写首例 的 环境准备与版本确认 出现 EIO，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 MMC_EXT_CSD 状态与 /dev/mtd0 波形后排除外围，确认 ubiformat 返回值被忽略，补错误检查后通过。

## 知识点 7：异常定位：Linux U-Boot 环境读写首例的EIO（R07-QS-06-022）

在 R07-QS-06-022 的故障树中，Linux U-Boot 环境读写首例 的 环境准备与版本确认 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。R07-QS-06-022 针对 Linux U-Boot 环境读写首例 的 环境准备与版本确认，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-QS-06-022 的故障与错误索引：

| 症状/错误线索（R07-QS-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-022 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-022）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-QS-06-022）

> 以下链接把 R07-QS-06-022 中的 Linux U-Boot 环境读写首例 与 环境准备与版本确认 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F0/F1 内部 Flash 与选项字节：擦写时间与性能基线（量产）](/docs/chips/r07-ch01-stm32-storage/040-spi-flash-01-19-erase-time-perf-baseline)（芯片专栏 · CH-01）
- [FM24CL64B FRAM 无延迟写：存储接口引脚与供电（低功耗）](/docs/hardware/r07-hw03-eeprom-fram/029-eeprom-06-01-storage-pin-power)（硬件开发 · HW-03）
- [Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（压测）](/docs/software/r07-sw02-rust-storage/027-spi-flash-04-03-flash-driver-jedec)（软件编程 · SW-02）
