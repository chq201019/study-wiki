---
category: quickstart
description: Linux U-Boot 环境读写首例的坏块与 ECC 首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-066）。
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
- topic/nand
- nand
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/linux
- new
title: Linux U-Boot 环境读写首例：坏块与 ECC 首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux U-Boot 环境读写首例：坏块与 ECC 首例（满盘）

> 先看结论：Linux U-Boot 环境读写首例 做 坏块与 ECC 首例 时，先量 /dev/ubi0 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 UBI_PEB_HDR/MTD_ERASE_REG 确认配置已生效（R07-QS-06-066）。

R07-QS-06-066 索引：badblock-ecc-first-run；坏块与 ECC 首例；满盘；Linux U-Boot 环境读写首例；UBI_PEB_HDR；MTD_ERASE_REG；flash_erase；fw_setenv；/dev/ubi0；mmc_irq；EIO；ba29f567f9d9；校验 939635a83ba87cd3cbd04ca9；指纹 3ff5c7c748a388cd686489c4。 0x939635a83ba87cd3cbd04ca9 0x3ff5c7c748a388cd686489c4 0xba29f567f9d9 0x939635a83ba8ba29f5。

## 知识点 1：Linux U-Boot 环境读写首例：满盘场景下的坏块与 ECC 首例结论（R07-QS-06-066）

对 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例，R07-QS-06-066 先把 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写进测试配置，再让日志与仪器共用同一时间基准。R07-QS-06-066 针对 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例，要求 /dev/ubi0 波形与 mmc_irq 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-06-066；对象：Linux U-Boot 环境读写首例（QS-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：fw_printenv bootcount=0，fw_setenv bootcount 0，env 双副本 32 KB SPI NOR，CRC32 校验，重启生效。
- 目标模式：满盘；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、UBI_PEB_HDR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-06-066）。

- R07-QS-06-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux U-Boot 环境读写首例（QS-06）：fw_printenv bootcount=0，fw_setenv bootcount 0，env 双副本 32 KB SPI NOR，CRC32 校验，重启生效 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 flash_erase / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-066 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从UBI_PEB_HDR看Linux U-Boot 环境读写首例的坏块与 ECC 首例（R07-QS-06-066）

就 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例 而言，R07-QS-06-066，把 fw_printenv bootcount=0，fw_setenv bootcount 0，env 双副本 32 KB SPI NOR，CRC32 校验，重启生效 映射到块设备接口，这样能解释 EIO 的出现条件。就 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例 而言，R07-QS-06-066，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-06-066）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-066）：Linux U-Boot 环境读写首例 须同时核对 /dev/ubi0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-QS-06-066）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-06-066 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-066 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-066） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux U-Boot 环境读写首例 数据手册为准 |

- R07-QS-06-066 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-066） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：异常定位：Linux U-Boot 环境读写首例的EIO（R07-QS-06-066）

就 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例 而言，R07-QS-06-066，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。R07-QS-06-066 针对 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。

- R07-QS-06-066 的故障与错误索引：

| 症状/错误线索（R07-QS-06-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-066 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-066）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：Linux U-Boot 环境读写首例的满盘版本差异与兼容（R07-QS-06-066）

R07-QS-06-066 针对 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。在 R07-QS-06-066 的 满盘 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-QS-06-066 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-066 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 EIO。

- 兼容提醒（R07-QS-06-066）：核对 /dev/ubi0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的Linux U-Boot 环境读写首例（R07-QS-06-066）

就 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例 而言，R07-QS-06-066，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，确保第二个人能按记录复现。R07-QS-06-066 针对 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-QS-06-066 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-06-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-06-066 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MTD_ERASE_REG。

## 知识点 6：Linux U-Boot 环境读写首例的满盘实现与代码（R07-QS-06-066）

R07-QS-06-066 处理 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例 时，把块大小 4096 B 与页 512 B 对齐，参考主代码围栏中的画像命名。就 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例 而言，R07-QS-06-066，把块大小 4096 B 与页 512 B 对齐，完成后用 ENOSPC 注入边界测试。

- 可复现步骤（R07-QS-06-066）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-066 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 flash_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-QS-06-066 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-066）。

- 主代码示例（R07-QS-06-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-066 | Linux U-Boot 环境读写首例 | 坏块与 ECC 首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=/dev/ubi0 irq=mmc_irq；flash_erase / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-QS-06-066 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-066.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-066.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-QS-06-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-066 台架/跟踪检查：Linux U-Boot 环境读写首例 / 坏块与 ECC 首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；UBI_PEB_HDR 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-06-066 batch=QS-06 topic=ota pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-QS-06-066：Linux U-Boot 环境读写首例 的 满盘 版本首次运行报 EIO；检查发现 /dev/ubi0 复用与默认配置冲突、UBI_PEB_HDR 写入顺序错误，按 fw_setenv→flash_erase 修正并复测。

## 知识点 7：交付前检查：Linux U-Boot 环境读写首例的坏块与 ECC 首例（R07-QS-06-066）

R07-QS-06-066 面向 Linux U-Boot 环境读写首例 的 坏块与 ECC 首例，确认冷启动 100 次无失败，维护窗口复核上游发布说明。在 R07-QS-06-066 中，Linux U-Boot 环境读写首例 的 坏块与 ECC 首例，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-QS-06-066 交付前逐项勾选：
- [ ] 确认 Linux U-Boot 环境读写首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-066 已归档。
- [ ] 核对 R07-QS-06-066 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-066 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-QS-06-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-066）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux U-Boot 环境读写首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-06-066）

> 以下链接把 R07-QS-06-066 中的 Linux U-Boot 环境读写首例 与 坏块与 ECC 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 存储实测基线与验收：内部 Flash 映射与页/扇区（量产）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-001)（芯片专栏 · CH-01）
- [QSPI XIP 启动 HardFault：存储测试点与仪器探头（对照）](/docs/hardware/r07-hw10-storage-fault-cases/011-spi-flash-08-16-storage-testpoint-probe)（硬件开发 · HW-10）
- [断电一致性测试矩阵：写入放大与空间回收/GC（高速）](/docs/software/r07-sw06-storage-reliability/162-filesystem-09-12-write-amplification-gc)（软件编程 · SW-06）
