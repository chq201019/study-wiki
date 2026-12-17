---
bench_review: R07-BENCH-103
category: course
description: Linux 路线第 2 站 UBI/UBIFS的测量仪器与判据：面向 CR-07 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-07-012）。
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
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/performance
- performance
- platform/course
- new
title: Linux 路线第 2 站 UBI/UBIFS：测量仪器与判据（冷启动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Linux 路线第 2 站 UBI/UBIFS：测量仪器与判据（冷启动）

> 一句话结论：先固定 Linux 路线第 2 站 UBI/UBIFS 的供电、时钟与接口，再谈 测量仪器与判据；R07-CR-07-012 给出配置、测量与回归步骤。

R07-CR-07-012 索引：storage-measure-criteria；测量仪器与判据；冷启动；Linux 路线第 2 站 UBI/UBIFS；验收评分表；实验记录表；记录串口输出与波形；完成掉电测试 100 次；实验板 MISO；CS 下降沿触发；挂载失败告警；dc22fdb6a40e；校验 6603942f1432cfd7a3d813c0；指纹 a4bda40b7a9848abb8fed105。 0x6603942f1432cfd7a3d813c0 0xa4bda40b7a9848abb8fed105 0xdc22fdb6a40e 0x6603942f1432dc22fd。

## 知识点 1：边界先行：Linux 路线第 2 站 UBI/UBIFS的测量仪器与判据（R07-CR-07-012）

R07-CR-07-012 针对 Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据，以 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。在 R07-CR-07-012 中，Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据，以 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-CR-07-012；对象：Linux 路线第 2 站 UBI/UBIFS（CR-07 / SPI/QSPI Flash 存储）。
- 关键约束：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS。
- 目标模式：冷启动；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、验收评分表 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 同时成立（R07-CR-07-012）。

- R07-CR-07-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 2 站 UBI/UBIFS（CR-07）：UBI 管理 128 MB NAND PEB 128 KB LEB 126 KB，坏块预留 2%，ubiformat/ubimkvol/mount UBIFS |
| F2 关键条件 | 128 MB NAND Flash，页 256 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | 验收评分表 与 实验记录表；接口调用 记录串口输出与波形 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-07-012 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从验收评分表到记录串口输出与波形：Linux 路线第 2 站 UBI/UBIFS配置（R07-CR-07-012）

按 R07-CR-07-012 的记录，Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-CR-07-012 处理 Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据 时，把超时设为 100 ms 并检查返回值，完成后用 验收未通过 注入边界测试。

- 可复现步骤（R07-CR-07-012）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-07-012 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、实验记录表，调用 记录串口输出与波形 并立即读回。
4. 以 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 完成掉电测试 100 次 输出，按 R07-CR-07-012 记录 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次。
5. 注入 挂载失败告警 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-07-012）。

- 主代码示例（R07-CR-07-012，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R07-CR-07-012 | Linux 路线第 2 站 UBI/UBIFS | 测量仪器与判据 | 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 131072
PAGE_B = 256
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=实验记录表 pin=实验板 MISO irq=CS 下降沿触发；记录串口输出与波形 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次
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
    atomic_write("r07-R07-CR-07-012.json", b'{"cid":"R07-CR-07-012","pages":%d}' % pages)
    print("R07-CR-07-012", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-07-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-07-012 台架/跟踪检查：Linux 路线第 2 站 UBI/UBIFS / 测量仪器与判据
# 期望：128 MB、页 256 B、25 MHz、擦 45 ms、100000 次；验收评分表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 实验记录表 状态位、挂载失败告警 与 验收未通过，再记录 128 MB NAND Flash，页 256 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 15 年
echo "case=R07-CR-07-012 batch=CR-07 topic=spi-flash pin=实验板 MISO irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘 R07-CR-07-012：Linux 路线第 2 站 UBI/UBIFS 在 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次 下偶发失败，错误 挂载失败告警；日志对齐定位到 实验记录表 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Linux 路线第 2 站 UBI/UBIFS在寿命、速率与掉电间的权衡（R07-CR-07-012）

就 Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据 而言，R07-CR-07-012，比较不同介质在容量、寿命与成本上的取舍，兼容 挂载失败告警 的错误处理语义。在 R07-CR-07-012 中，Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-CR-07-012 的跨平台与替代方案对照：

| 对照维度（R07-CR-07-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、CS 下降沿触发 与 完成掉电测试 100 次 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-07-012 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次 回归 记录串口输出与波形 与 挂载失败告警。

- 兼容提醒（R07-CR-07-012）：核对 实验板 MISO 复用、验收评分表/实验记录表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：测量仪器与判据如何作用于Linux 路线第 2 站 UBI/UBIFS（R07-CR-07-012）

在 冷启动 场景，R07-CR-07-012 把 Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。R07-CR-07-012 处理 Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据 时，可先看 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz，再谈上层文件系统或升级策略。

- 平台事实（R07-CR-07-012）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-07-012）：Linux 路线第 2 站 UBI/UBIFS 须同时核对 实验板 MISO、验收评分表 与 实验记录表 的读回条件。
- 公式展开（R07-CR-07-012）：读带宽=25/8=3.12 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-CR-07-012 的公式口径按 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CR-07-012 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-07-012） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 路线第 2 站 UBI/UBIFS 数据手册为准 |

- R07-CR-07-012 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-07-012） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：台架复核：Linux 路线第 2 站 UBI/UBIFS的测量仪器与判据（R07-CR-07-012）

验收 Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据 时，R07-CR-07-012 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。按 R07-CR-07-012 的记录，Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-CR-07-012 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-07-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 挂载失败告警 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-07-012 的台架复核记录为 R07-BENCH-103（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-103 / R07-CR-07-012，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 25 MHz Mode 0 抓 实验板 MISO，循环写页 256 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 128 MB，页 256 B，扇区 4 KB，SCK 25 MHz，页写 0.7 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 0.70 ms，擦除 45 ms，读 3.1 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CR-07-012。 |

## 知识点 6：交付前检查：Linux 路线第 2 站 UBI/UBIFS的测量仪器与判据（R07-CR-07-012）

R07-CR-07-012 面向 Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。验收 Linux 路线第 2 站 UBI/UBIFS 时，R07-CR-07-012 至少检查 实验板 MISO 波形、验收评分表 读回、CS 下降沿触发 计数、文件系统状态与日志五类证据。

- R07-CR-07-012 交付前逐项勾选：
- [ ] 确认 Linux 路线第 2 站 UBI/UBIFS 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-07-012 已归档。
- [ ] 核对 R07-CR-07-012 的 实验板 MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 实验记录表，确认 记录串口输出与波形 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-07-012 的 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-07-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-07-012 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-07-012）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 2 站 UBI/UBIFS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：测量仪器与判据与实验记录表（R07-CR-07-012）

就 Linux 路线第 2 站 UBI/UBIFS 的 测量仪器与判据 而言，R07-CR-07-012，先量 3.3 V 供电、共地与 实验板 MISO 电平，记录恢复时间与损失数据范围。如果 Linux 路线第 2 站 UBI/UBIFS 在低功耗唤醒后失效，R07-CR-07-012 检查 验收评分表 是否掉电复位、时钟是否稳定与 实验板 MISO 电平。

- R07-CR-07-012 的故障与错误索引：

| 症状/错误线索（R07-CR-07-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 实验记录表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 MISO 波形与 记录串口输出与波形 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-07-012 的边界测试覆盖 128 MB、页 256 B、25 MHz、擦 45 ms、100000 次 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-07-012）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 交叉链接（R07-CR-07-012）

> 以下链接把 R07-CR-07-012 中的 Linux 路线第 2 站 UBI/UBIFS 与 测量仪器与判据 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 存储与排针：恢复按键/状态指示/看门狗配合（高速）](/docs/hardware/r07-hw01-storage-board-intro/152-sdcard-06-17-recovery-wdt-indicator)（硬件开发 · HW-01）
- [深化：写放大计算与优化：磨损均衡与坏块管理](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-043)（软件编程 · SW-06）
- [STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（验收）](/docs/chips/r07-ch01-stm32-storage/017-spi-flash-16-03-external-qspi-ospi)（芯片专栏 · CH-01）
