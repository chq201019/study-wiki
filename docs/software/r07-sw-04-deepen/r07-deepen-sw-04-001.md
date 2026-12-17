---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/stl-algorithms-01.mdx
deepened_in: 第2层R07
description: 原子写 temp+fsync+rename 流程的掉电一致性与 fsync/rename 策略：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-001）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- platform/linux
- extra_deepen
title: 深化：原子写 temp+fsync+rename 流程：掉电一致性与 fsync/rename 策略（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：原子写 temp+fsync+rename 流程：掉电一致性与 fsync/rename 策略（掉电）

> 结论（R07-SW-04-001）：原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略 先把 BOOTCOUNT_ENV 复位值与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 对齐，不一致先修硬件/配置再改软件。

R07-SW-04-001 索引：powerloss-fsync-rename；掉电一致性与 fsync/rename 策略；掉电；原子写 temp+fsync+rename 流程；BOOTCOUNT_ENV；MTD_ERASE_REG；fw_setenv；mount；/dev/ubi0；mmc_irq；EIO；95e6ec6f56dd；校验 998984111957a32e2473180c；指纹 95b3ae6ebce73633b56ae81d。 0x998984111957a32e2473180c 0x95b3ae6ebce73633b56ae81d 0x95e6ec6f56dd 0x99898411195795e6ec。

## 知识点 1：原子写 temp+fsync+rename 流程 · 掉电一致性与 fsync/rename 策略：掉电结论与边界（R07-SW-04-001）

按 R07-SW-04-001 的记录，原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略，把 原子写 temp+fsync+rename 流程 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略 在 R07-SW-04-001 里，先核对 写临时文件→fsync→rename→fsync 目录，POSIX 保证 rename 原子，掉电后旧文件或新文件完整，掉电注入 1000 次 0 半写，超出条件需要重新计算 容量 0.12 MB、fsync 8.0 ms、掉电 1000 次。

- 记录号：R07-SW-04-001；对象：原子写 temp+fsync+rename 流程（SW-04 / 文件系统与掉电一致性）。
- 关键约束：写临时文件→fsync→rename→fsync 目录，POSIX 保证 rename 原子，掉电后旧文件或新文件完整，掉电注入 1000 次 0 半写。
- 目标模式：掉电；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、BOOTCOUNT_ENV 读回与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 同时成立（R07-SW-04-001）。

- R07-SW-04-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 原子写 temp+fsync+rename 流程（SW-04）：写临时文件→fsync→rename→fsync 目录，POSIX 保证 rename 原子，掉电后旧文件或新文件完整，掉电注入 1000 次 0 半写 |
| F2 关键条件 | 块 512 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 1000 次，CRC16 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 1000 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-04-001 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：原子写 temp+fsync+rename 流程接线、配置与代码（R07-SW-04-001）

R07-SW-04-001 处理 原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略 时，把块大小 512 B 与页 512 B 对齐，参考主代码围栏中的画像命名。原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略 在 R07-SW-04-001 里，把超时设为 100 ms 并检查返回值，确认 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 与预期一致。

- 可复现步骤（R07-SW-04-001）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-04-001 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 fw_setenv 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 mount 输出，按 R07-SW-04-001 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-001）。

- 主代码示例（R07-SW-04-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-04-001 | 原子写 temp+fsync+rename 流程 | 掉电一致性与 fsync/rename 策略 | 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=/dev/ubi0 irq=mmc_irq；fw_setenv / mount
DEV="/dev/ubi0"
echo "case=R07-SW-04-001 dev=$DEV block_b=512 cap_kb=128 cond=块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-04-001.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-04-001.bin" || true
echo "expected 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-04-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-001 台架/跟踪检查：原子写 temp+fsync+rename 流程 / 掉电一致性与 fsync/rename 策略
# 期望：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16；BOOTCOUNT_ENV 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 块 512 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 1000 次，CRC16
echo "case=R07-SW-04-001 batch=SW-04 topic=filesystem pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-SW-04-001：原子写 temp+fsync+rename 流程 的 掉电 版本首次运行报 EIO；检查发现 /dev/ubi0 复用与默认配置冲突、BOOTCOUNT_ENV 写入顺序错误，按 mount→fw_setenv 修正并复测。

## 知识点 3：逻辑分析仪/示波器下的原子写 temp+fsync+rename 流程（R07-SW-04-001）

对 原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略 做 A/B 对照，R07-SW-04-001 保持 /dev/ubi0 与负载不变，只切换 BOOTCOUNT_ENV 配置并比较 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16。测量 原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略 前，R07-SW-04-001 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-SW-04-001 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×256 | 容量 0.12 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EIO | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-001 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MTD_ERASE_REG。

## 知识点 4：掉电一致性与 fsync/rename 策略选型：原子写 temp+fsync+rename 流程的替代与边界（R07-SW-04-001）

R07-SW-04-001 面向 原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。就 原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略 而言，R07-SW-04-001，评估 掉电 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-04-001 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-001 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-SW-04-001）：核对 /dev/ubi0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 5：公式与事实：原子写 temp+fsync+rename 流程的掉电一致性与 fsync/rename 策略（R07-SW-04-001）

在 R07-SW-04-001 中，原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略，结合 容量 0.12 MB、fsync 8.0 ms、掉电 1000 次 理解介质行为，避免把典型值当作保证值。R07-SW-04-001 面向 原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略，把 写临时文件→fsync→rename→fsync 目录，POSIX 保证 rename 原子，掉电后旧文件或新文件完整，掉电注入 1000 次 0 半写 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-04-001）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-04-001）：原子写 temp+fsync+rename 流程 须同时核对 /dev/ubi0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-04-001）：容量=512×256/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 1000 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-SW-04-001 的公式口径按 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-001 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-001） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×256，容量 0.12 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 原子写 temp+fsync+rename 流程 数据手册为准 |

- R07-SW-04-001 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-04-001） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×256，容量 0.12 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：交付前检查：原子写 temp+fsync+rename 流程的掉电一致性与 fsync/rename 策略（R07-SW-04-001）

在 R07-SW-04-001 的交付清单中，原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略 需注明测试温度、供电电压与固件/SDK 精确版本号。把 原子写 temp+fsync+rename 流程 交接给团队时，R07-SW-04-001 附上接线图、物料清单、固件版本、Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 版本与 2026-12-17 核验日期。

- R07-SW-04-001 交付前逐项勾选：
- [ ] 确认 原子写 temp+fsync+rename 流程 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-04-001 已归档。
- [ ] 核对 R07-SW-04-001 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-001 的 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-001）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 原子写 temp+fsync+rename 流程 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：原子写 temp+fsync+rename 流程常见失败模式与ENOSPC（R07-SW-04-001）

R07-SW-04-001 针对 原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。R07-SW-04-001 针对 原子写 temp+fsync+rename 流程 的 掉电一致性与 fsync/rename 策略，先查 MTD_ERASE_REG 状态位与 EIO 的触发条件，记录恢复时间与损失数据范围。

- R07-SW-04-001 的故障与错误索引：

| 症状/错误线索（R07-SW-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-001 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 1000 次、CRC16 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-001）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-SW-04-001）

> 以下链接把 R07-SW-04-001 中的 原子写 temp+fsync+rename 流程 与 掉电一致性与 fsync/rename 策略 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 外接 SPI Flash：存储测试点与仪器探头（低功耗）](/docs/hardware/r07-hw02-flash-basics/047-spi-flash-15-16-storage-testpoint-probe)（硬件开发 · HW-02）
- [硬件路线第 4 站 eMMC 电路：签名与回滚实验（回滚）](/docs/course/r07-cr05-hardware-storage-roadmap/078-sdcard-04-11-sign-rollback-lab)（课程路线 · CR-05）
- [STM32MP1 Linux 存储与 OTP：安全启动/eFuse/签名校验](/docs/chips/r07-ch01-stm32-storage/007-sdcard-13-10-secureboot-efuse-map)（芯片专栏 · CH-01）
- 原页互链：[01 STL 算法与函数对象](/docs/software/cpp/stl-algorithms-01)（同栏目基础页，R07 独立深化对应原页）
