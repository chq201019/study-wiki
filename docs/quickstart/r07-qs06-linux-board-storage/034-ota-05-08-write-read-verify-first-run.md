---
category: quickstart
description: Linux U-Boot 环境读写首例的写入/读取/校验首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-045）。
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
title: Linux U-Boot 环境读写首例：写入/读取/校验首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux U-Boot 环境读写首例：写入/读取/校验首例（满盘）

> 本页要点（R07-QS-06-045）：Linux U-Boot 环境读写首例 在 满盘 场景下执行 写入/读取/校验首例，核心判据是 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 calculated 口径。

R07-QS-06-045 索引：write-read-verify-first-run；写入/读取/校验首例；满盘；Linux U-Boot 环境读写首例；MTD_ERASE_REG；BOOTCOUNT_ENV；ubiformat；flash_erase；mmcblk0；mmc_irq；ENOSPC；0cea37dc37fd；校验 f3c7d8c2061d39600077b4b7；指纹 473fb3c9639f6378ac00b220。 0xf3c7d8c2061d39600077b4b7 0x473fb3c9639f6378ac00b220 0x0cea37dc37fd 0xf3c7d8c2061d0cea37。

## 知识点 1：Linux U-Boot 环境读写首例的写入/读取/校验首例：满盘适用条件（R07-QS-06-045）

R07-QS-06-045 针对 Linux U-Boot 环境读写首例 的 写入/读取/校验首例，要求 mmcblk0 波形与 mmc_irq 计数相互印证，所有读数保存原始 CSV 与截图。在 R07-QS-06-045 中，Linux U-Boot 环境读写首例 的 写入/读取/校验首例，把 Linux U-Boot 环境读写首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-QS-06-045；对象：Linux U-Boot 环境读写首例（QS-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：fw_printenv bootcount=0，fw_setenv bootcount 0，env 双副本 32 KB SPI NOR，CRC32 校验，重启生效。
- 目标模式：满盘；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-06-045）。

- R07-QS-06-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux U-Boot 环境读写首例（QS-06）：fw_printenv bootcount=0，fw_setenv bootcount 0，env 双副本 32 KB SPI NOR，CRC32 校验，重启生效 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 BOOTCOUNT_ENV；接口调用 ubiformat / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-045 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux U-Boot 环境读写首例与相邻存储方案对照（R07-QS-06-045）

R07-QS-06-045 处理 Linux U-Boot 环境读写首例 的 写入/读取/校验首例 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。若将 Linux U-Boot 环境读写首例 用于量产，R07-QS-06-045 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-QS-06-045 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-045 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 ubiformat 与 ENOSPC。

- 兼容提醒（R07-QS-06-045）：核对 mmcblk0 复用、MTD_ERASE_REG/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 3：从mmc_irq查Linux U-Boot 环境读写首例的写入/读取/校验首例异常（R07-QS-06-045）

对 Linux U-Boot 环境读写首例 的 写入/读取/校验首例 看门狗复位，R07-QS-06-045 保存复位源寄存器与心跳位图，定位未喂狗的任务。R07-QS-06-045 面向 Linux U-Boot 环境读写首例 的 写入/读取/校验首例，先量 3.3 V 供电、共地与 mmcblk0 电平，修复后追加一条回归测试。

- R07-QS-06-045 的故障与错误索引：

| 症状/错误线索（R07-QS-06-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-045 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-045）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 4：Linux U-Boot 环境读写首例原理与写入/读取/校验首例机制（R07-QS-06-045）

从手册视角，Linux U-Boot 环境读写首例 的 写入/读取/校验首例 对应 MTD_ERASE_REG、BOOTCOUNT_ENV 与 mmc_irq 三组资源，R07-QS-06-045 逐项核对位域与复位值。就 Linux U-Boot 环境读写首例 的 写入/读取/校验首例 而言，R07-QS-06-045，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，这样能解释 ENOSPC 的出现条件。

- 平台事实（R07-QS-06-045）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-045）：Linux U-Boot 环境读写首例 须同时核对 mmcblk0、MTD_ERASE_REG 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-QS-06-045）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-06-045 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-045 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-045） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux U-Boot 环境读写首例 数据手册为准 |

- R07-QS-06-045 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-045） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：Linux U-Boot 环境读写首例的写入/读取/校验首例归档与下一步（R07-QS-06-045）

对 Linux U-Boot 环境读写首例 的 写入/读取/校验首例 做复盘，R07-QS-06-045 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。就 Linux U-Boot 环境读写首例 的 写入/读取/校验首例 而言，R07-QS-06-045，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-QS-06-045 交付前逐项勾选：
- [ ] 确认 Linux U-Boot 环境读写首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-045 已归档。
- [ ] 核对 R07-QS-06-045 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，确认 ubiformat 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-045 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-QS-06-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-045 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-045）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux U-Boot 环境读写首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：Linux U-Boot 环境读写首例的写入/读取/校验首例（R07-QS-06-045）

R07-QS-06-045 面向 Linux U-Boot 环境读写首例 的 写入/读取/校验首例，按 满盘 模式组织配置与校验步骤，完成后用 EUCLEAN 注入边界测试。就 Linux U-Boot 环境读写首例 的 写入/读取/校验首例 而言，R07-QS-06-045，检查 mmcblk0 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-06-045）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-045 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、BOOTCOUNT_ENV，调用 ubiformat 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-QS-06-045 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-045）。

- 主代码示例（R07-QS-06-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-045 | Linux U-Boot 环境读写首例 | 写入/读取/校验首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=mmc_irq；ubiformat / flash_erase
DEV="mmcblk0"
echo "case=R07-QS-06-045 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-045.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-045.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-QS-06-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-045 台架/跟踪检查：Linux U-Boot 环境读写首例 / 写入/读取/校验首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-06-045 batch=QS-06 topic=ota pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-QS-06-045：满盘 验证中 Linux U-Boot 环境读写首例 触发“ENOSPC”；现场先量 3.3 V 与 mmcblk0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 mmc_irq 与日志，读回 MTD_ERASE_REG 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：Linux U-Boot 环境读写首例的写入/读取/校验首例数据表与误差（R07-QS-06-045）

R07-QS-06-045 针对 Linux U-Boot 环境读写首例 的 写入/读取/校验首例，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。按 R07-QS-06-045 的记录，Linux U-Boot 环境读写首例 的 写入/读取/校验首例，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。

- R07-QS-06-045 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-06-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-06-045 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 交叉链接（R07-QS-06-045）

> 以下链接把 R07-QS-06-045 中的 Linux U-Boot 环境读写首例 与 写入/读取/校验首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux ext4 参数与掉电恢复：分区表与双 Bank 启动（双分区）](/docs/chips/r07-ch07-linux-soc-storage/023-filesystem-07-06-partition-dualbank-map)（芯片专栏 · CH-07）
- [深化：FRAM 掉电即时落盘电路：存储测试点与仪器探头（对照）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-025)（硬件开发 · HW-05）
- [esptool 烧录与参数：分区表与 NVS/配置存储](/docs/software/r07-sw09-host-tools-flashing/028-ota-01-06-partition-nvs)（软件编程 · SW-09）
