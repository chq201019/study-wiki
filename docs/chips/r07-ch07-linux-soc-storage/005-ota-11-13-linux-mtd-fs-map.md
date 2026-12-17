---
category: chips
description: Linux 量产镜像与加密的MTD/UBI/UBIFS/ext4 支持：面向 CH-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-011）。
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
title: Linux 量产镜像与加密：MTD/UBI/UBIFS/ext4 支持（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 量产镜像与加密：MTD/UBI/UBIFS/ext4 支持（坏块）

> 本页要点（R07-CH-07-011）：Linux 量产镜像与加密 在 坏块 场景下执行 MTD/UBI/UBIFS/ext4 支持，核心判据是 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 calculated 口径。

R07-CH-07-011 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；坏块；Linux 量产镜像与加密；MMC_EXT_CSD；UBI_PEB_HDR；fw_setenv；ubiformat；mmcblk0；mmc_irq；EIO；c09c49ab6c2b；校验 d39445bdead9134589823bdf；指纹 46f280f4855ab9750a9d68a2。 0xd39445bdead9134589823bdf 0x46f280f4855ab9750a9d68a2 0xc09c49ab6c2b 0xd39445bdead9c09c49。

## 知识点 1：边界先行：Linux 量产镜像与加密的MTD/UBI/UBIFS/ext4 支持（R07-CH-07-011）

R07-CH-07-011 面向 Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持，要求 mmcblk0 波形与 mmc_irq 计数相互印证，任一层不吻合就回到故障树。R07-CH-07-011 关注的不是孤立读数，而是 Linux 量产镜像与加密 从 mmcblk0 激励到 MMC_EXT_CSD 状态再到 fw_setenv 返回值的证据链。

- 记录号：R07-CH-07-011；对象：Linux 量产镜像与加密（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：RKDevTool 烧录 update.img 4 GB 3 min，dm-crypt LUKS2 加密数据分区 AES-256-XTS 性能 -15%，密钥存 TEE。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-011）。

- R07-CH-07-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 量产镜像与加密（CH-07）：RKDevTool 烧录 update.img 4 GB 3 min，dm-crypt LUKS2 加密数据分区 AES-256-XTS 性能 -15%，密钥存 TEE |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 fw_setenv / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-011 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：Linux 量产镜像与加密的MTD/UBI/UBIFS/ext4 支持（R07-CH-07-011）

Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-07-011 里，按 坏块 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-CH-07-011 处理 Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持 时，把超时设为 100 ms 并检查返回值，完成后用 ENOSPC 注入边界测试。

- 可复现步骤（R07-CH-07-011）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-011 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 fw_setenv 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-CH-07-011 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-011）。

- 主代码示例（R07-CH-07-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-011 | Linux 量产镜像与加密 | MTD/UBI/UBIFS/ext4 支持 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=mmc_irq；fw_setenv / ubiformat
DEV="mmcblk0"
echo "case=R07-CH-07-011 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-011.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-011.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-011 台架/跟踪检查：Linux 量产镜像与加密 / MTD/UBI/UBIFS/ext4 支持
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-011 batch=CH-07 topic=ota pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-CH-07-011：Linux 量产镜像与加密 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 EIO；日志对齐定位到 UBI_PEB_HDR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Linux 量产镜像与加密的MTD/UBI/UBIFS/ext4 支持归档与下一步（R07-CH-07-011）

R07-CH-07-011 面向 Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。R07-CH-07-011 针对 Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-CH-07-011 交付前逐项勾选：
- [ ] 确认 Linux 量产镜像与加密 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-011 已归档。
- [ ] 核对 R07-CH-07-011 的 mmcblk0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-011 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-011）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 量产镜像与加密 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux 量产镜像与加密的MTD/UBI/UBIFS/ext4 支持：手册口径（R07-CH-07-011）

R07-CH-07-011 强调 Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持 存在共享资源竞争：mmcblk0、MMC_EXT_CSD 与缓冲区都需在初始化阶段一次性规划。Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-07-011 里，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-07-011）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-CH-07-011）：Linux 量产镜像与加密 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-CH-07-011）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-07-011 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-07-011 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-011） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux 量产镜像与加密 数据手册为准 |

- R07-CH-07-011 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-011） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：异常定位：Linux 量产镜像与加密的EIO（R07-CH-07-011）

按 R07-CH-07-011 的记录，Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持，确认时钟、写保护与空间余量，确认 mmc_irq 计数与事件数一致。就 Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-07-011，注入 ENOSPC 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-CH-07-011 的故障与错误索引：

| 症状/错误线索（R07-CH-07-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-011 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-011）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 6：Linux 量产镜像与加密跨平台对照与选型（R07-CH-07-011）

R07-CH-07-011 针对 Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。在 R07-CH-07-011 中，Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，把差异写入迁移检查表。

- R07-CH-07-011 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-011 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-CH-07-011）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 量产镜像与加密的MTD/UBI/UBIFS/ext4 支持实测与复核（R07-CH-07-011）

在 R07-CH-07-011 的台架记录中，Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。就 Linux 量产镜像与加密 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-07-011，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-CH-07-011 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-011 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 交叉链接（R07-CH-07-011）

> 以下链接把 R07-CH-07-011 中的 Linux 量产镜像与加密 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF 自定义分区表首例：空间不足/满盘首例（长稳）](/docs/quickstart/r07-qs-01-deepen/r07-deepen-qs-01-009)（快速上手 · QS-01）
- [存储热设计与 Flash 高温写：存储故障根因与复位恢复（低功耗）](/docs/hardware/r07-hw08-storage-reliability-emc/125-filesystem-10-20-storage-fault-rootcause)（硬件开发 · HW-08）
- [LittleFS 日志结构与提交：镜像制作与烧录/日志读取（验收）](/docs/software/r07-sw04-fs-powerloss-principles/101-filesystem-06-19-image-flash-log)（软件编程 · SW-04）
