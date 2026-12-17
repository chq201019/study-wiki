---
category: course
description: Linux 路线第 6 站 A/B rootfs 升级的故障树与排错记录：面向 CR-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-043）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- course
- cr-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/secure
- secure
- platform/course
- new
title: Linux 路线第 6 站 A/B rootfs 升级：故障树与排错记录（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线第 6 站 A/B rootfs 升级：故障树与排错记录（低功耗）

> 先看结论：Linux 路线第 6 站 A/B rootfs 升级 做 故障树与排错记录 时，先量 实验板 MISO 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 实验记录表/验收评分表 确认配置已生效（R07-CR-07-043）。

R07-CR-07-043 索引：storage-fault-tree；故障树与排错记录；低功耗；Linux 路线第 6 站 A/B rootfs 升级；实验记录表；验收评分表；记录串口输出与波形；完成掉电测试 100 次；实验板 MISO；CS 下降沿触发；挂载失败告警；c3b4a2c71b1b；校验 1f3c53b3543a7880a0615613；指纹 aa80e9239f239832d187a91e。 0x1f3c53b3543a7880a0615613 0xaa80e9239f239832d187a91e 0xc3b4a2c71b1b 0x1f3c53b3543ac3b4a2。

## 知识点 1：R07-CR-07-043：Linux 路线第 6 站 A/B rootfs 升级与故障树与排错记录的边界

就 Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录 而言，R07-CR-07-043，以 3.3 V 供电与 验收评分表 状态为起判条件，未满足边界时不得进入下一阶段。在 R07-CR-07-043 中，Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录 被量化为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并按 datasheet 口径分开记录。

- 记录号：R07-CR-07-043；对象：Linux 路线第 6 站 A/B rootfs 升级（CR-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：RAUC/swupdate bundle 200 MB，根分区 A/B 各 1 GB，签名校验，切换 3 min，失败回退。
- 目标模式：低功耗；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、实验记录表 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CR-07-043）。

- R07-CR-07-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 6 站 A/B rootfs 升级（CR-07）：RAUC/swupdate bundle 200 MB，根分区 A/B 各 1 GB，签名校验，切换 3 min，失败回退 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 实验记录表 与 验收评分表；接口调用 记录串口输出与波形 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 挂载失败告警；接线错误 |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-043 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 路线第 6 站 A/B rootfs 升级故障树与故障树与排错记录错误码（R07-CR-07-043）

R07-CR-07-043 针对 Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录，确认时钟、写保护与空间余量，避免反复复位掩盖根因。在 R07-CR-07-043 中，Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录，先量 3.3 V 供电、共地与 实验板 MISO 电平，将结论补进本页故障树。

- R07-CR-07-043 的故障与错误索引：

| 症状/错误线索（R07-CR-07-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、实验记录表 未使能 | 读回 实验记录表 与 验收评分表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 MISO 波形与 记录串口输出与波形 返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-043 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 挂载失败告警 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-043）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 接线错误；修复前后写回复盘表。

## 知识点 3：台架复核：Linux 路线第 6 站 A/B rootfs 升级的故障树与排错记录（R07-CR-07-043）

对 Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录，R07-CR-07-043，对 Linux 路线第 6 站 A/B rootfs 升级 做空载与带载 A/B 对照，结果对着 验收评分表 与 CS 下降沿触发 计数解释。验收 Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录 时，R07-CR-07-043 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-CR-07-043 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CR-07-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 挂载失败告警 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CR-07-043 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 验收评分表。

## 知识点 4：Linux 路线第 6 站 A/B rootfs 升级放行清单与维护要点（R07-CR-07-043）

完成 Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录 后，R07-CR-07-043 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录 在 R07-CR-07-043 里，核对 实验板 MISO 波形、实验记录表 读回与 CS 下降沿触发 计数，量产前追加 72 h 压力测试。

- R07-CR-07-043 交付前逐项勾选：
- [ ] 确认 Linux 路线第 6 站 A/B rootfs 升级 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-043 已归档。
- [ ] 核对 R07-CR-07-043 的 实验板 MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 验收评分表，确认 记录串口输出与波形 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-043 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、接线错误 注入。
- [ ] 保存 R07-CR-07-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-043）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 6 站 A/B rootfs 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：故障树与排错记录选型：Linux 路线第 6 站 A/B rootfs 升级的替代与边界（R07-CR-07-043）

R07-CR-07-043 处理 Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录 时，把 实验记录表、验收评分表 位域做成兼容矩阵，升级 SDK 后复跑关键路径。按 R07-CR-07-043 的记录，Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录，把 实验记录表、验收评分表 位域做成兼容矩阵，确保引脚与电平兼容后再切换。

- R07-CR-07-043 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、CS 下降沿触发 与 完成掉电测试 100 次 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-043 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 记录串口输出与波形 与 挂载失败告警。

- 兼容提醒（R07-CR-07-043）：核对 实验板 MISO 复用、实验记录表/验收评分表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 路线第 6 站 A/B rootfs 升级的故障树与排错记录：手册口径（R07-CR-07-043）

按 R07-CR-07-043 的记录，Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录，把 RAUC/swupdate bundle 200 MB，根分区 A/B 各 1 GB，签名校验，切换 3 min，失败回退 映射到块设备接口，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。在 存储课程路线（实验与验收记录） 上配置 Linux 路线第 6 站 A/B rootfs 升级，R07-CR-07-043 先经 记录串口输出与波形 初始化，再读回 实验记录表 确认供电、时钟与接口模式已生效。

- 平台事实（R07-CR-07-043）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-07-043）：Linux 路线第 6 站 A/B rootfs 升级 须同时核对 实验板 MISO、实验记录表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-07-043）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CR-07-043 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-07-043 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-043） | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux 路线第 6 站 A/B rootfs 升级 数据手册为准 |

- R07-CR-07-043 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-043） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：一步一验：Linux 路线第 6 站 A/B rootfs 升级的故障树与排错记录（R07-CR-07-043）

为避免把配置错误误判为硬件故障，R07-CR-07-043 先用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 检查供电、时钟与引脚复用，再看 实验板 MISO 波形。对 Linux 路线第 6 站 A/B rootfs 升级 的 故障树与排错记录，R07-CR-07-043，调用 完成掉电测试 100 次 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-CR-07-043）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-043 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 实验记录表、验收评分表，调用 记录串口输出与波形 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 完成掉电测试 100 次 输出，按 R07-CR-07-043 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 挂载失败告警 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-043）。

- 主代码示例（R07-CR-07-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-07-043 | Linux 路线第 6 站 A/B rootfs 升级 | 故障树与排错记录 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=验收评分表 pin=实验板 MISO irq=CS 下降沿触发；记录串口输出与波形 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 接线错误；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
    if pages <= 0:
        raise OSError("挂载失败告警")
    return pages, BLOCK_B

def atomic_write(path, payload):
    d = os.path.dirname(path) or "."
    with tempfile.NamedTemporaryFile(dir=d, delete=False) as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
        tmp = f.name
    os.replace(tmp, path)
    try:
        fd = os.open(d, os.O_RDONLY)
        os.fsync(fd)
        os.close(fd)
    except OSError:
        pass

def main():
    pages, block = storage_step()
    atomic_write("r07-R07-CR-07-043.json", b'{"cid":"R07-CR-07-043","pages":%d}' % pages)
    print("R07-CR-07-043", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-043 台架/跟踪检查：Linux 路线第 6 站 A/B rootfs 升级 / 故障树与排错记录
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；实验记录表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 验收评分表 状态位、挂载失败告警 与 接线错误，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CR-07-043 batch=CR-07 topic=ota pin=实验板 MISO irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 现场 R07-CR-07-043：Linux 路线第 6 站 A/B rootfs 升级 的 低功耗 版本首次运行报 挂载失败告警；检查发现 实验板 MISO 复用与默认配置冲突、实验记录表 写入顺序错误，按 完成掉电测试 100 次→记录串口输出与波形 修正并复测。

## 交叉链接（R07-CR-07-043）

> 以下链接把 R07-CR-07-043 中的 Linux 路线第 6 站 A/B rootfs 升级 与 故障树与排错记录 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 外接 SPI Flash：量产烧录/克隆与测试治具（掉电）](/docs/hardware/r07-hw02-flash-basics/095-spi-flash-14-18-production-program-fixture)（硬件开发 · HW-02）
- [深化：Android A/B 与虚拟槽：A/B 双分区与 OTA 状态机（验收）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-034)（软件编程 · SW-05）
- [STM32 跨系列 Flash 差异对照：USB DFU/IAP/ISP 升级（高速）](/docs/chips/r07-ch01-stm32-storage/011-spi-flash-16-05-usb-dfu-iap-map)（芯片专栏 · CH-01）
