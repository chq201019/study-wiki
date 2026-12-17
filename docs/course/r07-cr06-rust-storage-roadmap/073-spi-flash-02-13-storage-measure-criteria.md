---
category: course
description: Rust 路线第 2 站 embedded-storage traits的测量仪器与判据：面向 CR-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-06-073）。
round: R07
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- course
- cr-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/performance
- performance
- platform/course
- new
title: Rust 路线第 2 站 embedded-storage traits：测量仪器与判据（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 路线第 2 站 embedded-storage traits：测量仪器与判据（双分区）

> 一句话结论：先固定 Rust 路线第 2 站 embedded-storage traits 的供电、时钟与接口，再谈 测量仪器与判据；R07-CR-06-073 给出配置、测量与回归步骤。

R07-CR-06-073 索引：storage-measure-criteria；测量仪器与判据；双分区；Rust 路线第 2 站 embedded-storage traits；实验记录表；接线检查表；填写验收复盘表；完成掉电测试 100 次；实验板 MISO；掉电测试触发；验收未通过；70c247ede28b；校验 9dafe087d10718531fb26c07；指纹 33ec61ff1d5905076ce5d6e3。 0x9dafe087d10718531fb26c07 0x33ec61ff1d5905076ce5d6e3 0x70c247ede28b 0x9dafe087d10770c247。

## 知识点 1：边界先行：Rust 路线第 2 站 embedded-storage traits的测量仪器与判据（R07-CR-06-073）

在 R07-CR-06-073 中，Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据，把 测量仪器与判据 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-CR-06-073 处理 Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据 时，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-CR-06-073；对象：Rust 路线第 2 站 embedded-storage traits（CR-06 / SPI/QSPI Flash 存储）。
- 关键约束：ReadNorFlash/NorFlash、Error 类型、对齐检查、内存块设备 mock 测试 12 例。
- 目标模式：双分区；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、实验记录表 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-CR-06-073）。

- R07-CR-06-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线第 2 站 embedded-storage traits（CR-06）：ReadNorFlash/NorFlash、Error 类型、对齐检查、内存块设备 mock 测试 12 例 |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | 实验记录表 与 接线检查表；接口调用 填写验收复盘表 / 完成掉电测试 100 次 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 掉电测试触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-06-073 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust 路线第 2 站 embedded-storage traits放行清单与维护要点（R07-CR-06-073）

R07-CR-06-073 面向 Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。验收记录（R07-CR-06-073）需包含失败用例与恢复时间：Rust 路线第 2 站 embedded-storage traits 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-CR-06-073 交付前逐项勾选：
- [ ] 确认 Rust 路线第 2 站 embedded-storage traits 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-06-073 已归档。
- [ ] 核对 R07-CR-06-073 的 实验板 MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 接线检查表，确认 填写验收复盘表 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-06-073 的 64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、接线错误 注入。
- [ ] 保存 R07-CR-06-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-06-073 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-06-073）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线第 2 站 embedded-storage traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust 路线第 2 站 embedded-storage traits常见失败模式与接线错误（R07-CR-06-073）

R07-CR-06-073 针对 Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据，先查 接线检查表 状态位与 验收未通过 的触发条件，记录恢复时间与损失数据范围。排查 Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据 死锁时，R07-CR-06-073 记录任务等待链与持锁任务，并检查超时返回值 接线错误。

- R07-CR-06-073 的故障与错误索引：

| 症状/错误线索（R07-CR-06-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、实验记录表 未使能 | 读回 实验记录表 与 接线检查表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 MISO 波形与 填写验收复盘表 返回值 | 修正配置、擦除对齐或超时 |
| 接线错误 | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-06-073 的边界测试覆盖 64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-06-073）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 知识点 4：Rust 路线第 2 站 embedded-storage traits与相邻存储方案对照（R07-CR-06-073）

跨平台移植检查（R07-CR-06-073）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。在 R07-CR-06-073 中，Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据，评估 双分区 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-CR-06-073 的跨平台与替代方案对照：

| 对照维度（R07-CR-06-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 填写验收复盘表 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、掉电测试触发 与 完成掉电测试 100 次 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-06-073 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次 回归 填写验收复盘表 与 验收未通过。

- 兼容提醒（R07-CR-06-073）：核对 实验板 MISO 复用、实验记录表/接线检查表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的Rust 路线第 2 站 embedded-storage traits（R07-CR-06-073）

按 R07-CR-06-073 的记录，Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。R07-CR-06-073 针对 Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据，同时记录 实验板 MISO 波形与 实验记录表 读回，测量时长不少于 30 min。

- R07-CR-06-073 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-06-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 验收未通过 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-06-073 的数值口径为 datasheet，在 64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 接线检查表。

## 知识点 6：从实验记录表看Rust 路线第 2 站 embedded-storage traits的测量仪器与判据（R07-CR-06-073）

就 Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据 而言，R07-CR-06-073，依据 存储课程路线（实验与验收记录） 手册核对位域与复位值，确认 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次 落在容差内。状态机视角（R07-CR-06-073）：Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据 要覆盖上电、配置、读写、提交与恢复五类事件，验收未通过 只是可观测表象之一。

- 平台事实（R07-CR-06-073）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-06-073）：Rust 路线第 2 站 embedded-storage traits 须同时核对 实验板 MISO、实验记录表 与 接线检查表 的读回条件。
- 公式展开（R07-CR-06-073）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-CR-06-073 的公式口径按 64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-06-073 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-06-073） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust 路线第 2 站 embedded-storage traits 数据手册为准 |

- R07-CR-06-073 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-06-073） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：代码路径：Rust 路线第 2 站 embedded-storage traits的测量仪器与判据（R07-CR-06-073）

就 Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据 而言，R07-CR-06-073，保留 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 日志并导出原始读数，将结果写入验收记录与归档。对 Rust 路线第 2 站 embedded-storage traits 的 测量仪器与判据，R07-CR-06-073，按 双分区 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-CR-06-073）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-06-073 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 实验记录表、接线检查表，调用 填写验收复盘表 并立即读回。
4. 以 64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 完成掉电测试 100 次 输出，按 R07-CR-06-073 记录 JEDEC/ID、页 512 B、擦 600 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 验收未通过 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-06-073）。

- 主代码示例（R07-CR-06-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-06-073 | Rust 路线第 2 站 embedded-storage traits | 测量仪器与判据 | 64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 65536
PAGE_B = 512
BLOCK_B = 65536
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=接线检查表 pin=实验板 MISO irq=掉电测试触发；填写验收复盘表 / 完成掉电测试 100 次
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 接线错误；条件 64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次
    if pages <= 0:
        raise OSError("验收未通过")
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
    atomic_write("r07-R07-CR-06-073.json", b'{"cid":"R07-CR-06-073","pages":%d}' % pages)
    print("R07-CR-06-073", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-06-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-06-073 台架/跟踪检查：Rust 路线第 2 站 embedded-storage traits / 测量仪器与判据
# 期望：64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次；实验记录表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 接线检查表 状态位、验收未通过 与 接线错误，再记录 64 MB SPI NOR，页 512 B、扇区 64 KB、SCK 133 MHz，擦除 600 ms，耐久 1000000 次，保留 10 年
echo "case=R07-CR-06-073 batch=CR-06 topic=spi-flash pin=实验板 MISO irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘 R07-CR-06-073：Rust 路线第 2 站 embedded-storage traits 在 64 MB、页 512 B、133 MHz、擦 600 ms、1000000 次 下偶发失败，错误 验收未通过；日志对齐定位到 接线检查表 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-CR-06-073）

> 以下链接把 R07-CR-06-073 中的 Rust 路线第 2 站 embedded-storage traits 与 测量仪器与判据 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [恢复按键与双 Bank 状态指示：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw06-ota-boot-hardware/107-ota-13-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [rpi-imager 与 balenaEtcher：镜像制作与烧录/日志读取](/docs/software/r07-sw09-host-tools-flashing/039-filesystem-07-19-image-flash-log)（软件编程 · SW-09）
- [深化：STM32L4 系列：家族定位与命名规则（实战）](/docs/chips/ch-01-deepen/035-shenhua-obj13-asp01)（芯片专栏 · CH-01）
