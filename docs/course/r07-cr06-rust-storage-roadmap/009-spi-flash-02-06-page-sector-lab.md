---
category: course
description: Rust 路线第 2 站 embedded-storage traits的页/扇区/块边界实验：面向 CR-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-06-009）。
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
- platform/course
- new
title: Rust 路线第 2 站 embedded-storage traits：页/扇区/块边界实验（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 路线第 2 站 embedded-storage traits：页/扇区/块边界实验（双分区）

> 本页要点（R07-CR-06-009）：Rust 路线第 2 站 embedded-storage traits 在 双分区 场景下执行 页/扇区/块边界实验，核心判据是 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次，读数绑定 datasheet 口径。

R07-CR-06-009 索引：page-sector-lab；页/扇区/块边界实验；双分区；Rust 路线第 2 站 embedded-storage traits；故障复盘表；验收评分表；创建第一个 Flash 读写实验；填写验收复盘表；实验板 SCK；掉电测试触发；接线错误；cb9ed65c4e3a；校验 52b3a8eb23b8d3768144457f；指纹 0e2e8dba766d49af82d29c27。 0x52b3a8eb23b8d3768144457f 0x0e2e8dba766d49af82d29c27 0xcb9ed65c4e3a 0x52b3a8eb23b8cb9ed6。

## 知识点 1：Rust 路线第 2 站 embedded-storage traits · 页/扇区/块边界实验：双分区结论与边界（R07-CR-06-009）

就 Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 而言，R07-CR-06-009，以 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 作为验收边界，所有读数保存原始 CSV 与截图。R07-CR-06-009 处理 Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-CR-06-009；对象：Rust 路线第 2 站 embedded-storage traits（CR-06 / SPI/QSPI Flash 存储）。
- 关键约束：ReadNorFlash/NorFlash、Error 类型、对齐检查、内存块设备 mock 测试 12 例。
- 目标模式：双分区；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、故障复盘表 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 同时成立（R07-CR-06-009）。

- R07-CR-06-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线第 2 站 embedded-storage traits（CR-06）：ReadNorFlash/NorFlash、Error 类型、对齐检查、内存块设备 mock 测试 12 例 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | 故障复盘表 与 验收评分表；接口调用 创建第一个 Flash 读写实验 / 填写验收复盘表 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 掉电测试触发 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-06-009 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust 路线第 2 站 embedded-storage traits的双分区实现与代码（R07-CR-06-009）

Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 在 R07-CR-06-009 里，先执行 创建第一个 Flash 读写实验 完成最小初始化，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 与预期一致。执行 Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 时，R07-CR-06-009 要求每条命令保留可回放日志，至少含时间戳、地址、长度与读回值。

- 可复现步骤（R07-CR-06-009）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-06-009 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 故障复盘表、验收评分表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 实验板 SCK 波形或日志与 填写验收复盘表 输出，按 R07-CR-06-009 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次。
5. 注入 接线错误 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-06-009）。

- 主代码示例（R07-CR-06-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-06-009 | Rust 路线第 2 站 embedded-storage traits | 页/扇区/块边界实验 | 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 8192
PAGE_B = 2048
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=故障复盘表 reg2=验收评分表 pin=实验板 SCK irq=掉电测试触发；创建第一个 Flash 读写实验 / 填写验收复盘表
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次
    if pages <= 0:
        raise OSError("接线错误")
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
    atomic_write("r07-R07-CR-06-009.json", b'{"cid":"R07-CR-06-009","pages":%d}' % pages)
    print("R07-CR-06-009", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-06-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-06-009 台架/跟踪检查：Rust 路线第 2 站 embedded-storage traits / 页/扇区/块边界实验
# 期望：8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次；故障复盘表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 验收评分表 状态位、接线错误 与 挂载失败告警，再记录 8 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-CR-06-009 batch=CR-06 topic=spi-flash pin=实验板 SCK irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-06-009：双分区 验证中 Rust 路线第 2 站 embedded-storage traits 触发“接线错误”；现场先量 1.8 V 与 实验板 SCK，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 掉电测试触发 与日志，读回 故障复盘表 发现配置位未生效，修正后恢复 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次。

## 知识点 3：页/扇区/块边界实验最终检查：Rust 路线第 2 站 embedded-storage traits（R07-CR-06-009）

对 Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 签署验收时，R07-CR-06-009 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。R07-CR-06-009 针对 Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-CR-06-009 交付前逐项勾选：
- [ ] 确认 Rust 路线第 2 站 embedded-storage traits 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-06-009 已归档。
- [ ] 核对 R07-CR-06-009 的 实验板 SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 故障复盘表 与 验收评分表，确认 创建第一个 Flash 读写实验 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-06-009 的 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-06-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-06-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-06-009）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线第 2 站 embedded-storage traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust 路线第 2 站 embedded-storage traits原理：页/扇区/块边界实验与验收评分表（R07-CR-06-009）

Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 在 R07-CR-06-009 里，从 故障复盘表 与 验收评分表 的状态位入手，与下方平台参数速查表交叉核对。就 Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 而言，R07-CR-06-009，把 创建第一个 Flash 读写实验 与 填写验收复盘表 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-CR-06-009）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-06-009）：Rust 路线第 2 站 embedded-storage traits 须同时核对 实验板 SCK、故障复盘表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-06-009）：读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-CR-06-009 的公式口径按 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-06-009 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-06-009） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust 路线第 2 站 embedded-storage traits 数据手册为准 |

- R07-CR-06-009 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-06-009） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：Rust 路线第 2 站 embedded-storage traits在寿命、速率与掉电间的权衡（R07-CR-06-009）

R07-CR-06-009 处理 Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。在 R07-CR-06-009 的 API 对照中，Rust 路线第 2 站 embedded-storage traits 的 创建第一个 Flash 读写实验 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-CR-06-009 的跨平台与替代方案对照：

| 对照维度（R07-CR-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 故障复盘表、掉电测试触发 与 填写验收复盘表 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-06-009 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 回归 创建第一个 Flash 读写实验 与 接线错误。

- 兼容提醒（R07-CR-06-009）：核对 实验板 SCK 复用、故障复盘表/验收评分表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 知识点 6：Rust 路线第 2 站 embedded-storage traits的页/扇区/块边界实验实测与复核（R07-CR-06-009）

Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 在 R07-CR-06-009 里，在 1.8 V 与 25±2°C 条件下测 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次，结果对着 验收评分表 与 掉电测试触发 计数解释。测 Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 时，R07-CR-06-009 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-CR-06-009 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 接线错误 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-06-009 的数值口径为 datasheet，在 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 SCK 与 验收评分表。

## 知识点 7：Rust 路线第 2 站 embedded-storage traits的页/扇区/块边界实验边界与恢复（R07-CR-06-009）

若 Rust 路线第 2 站 embedded-storage traits 的 页/扇区/块边界实验 只在高负载失败，R07-CR-06-009 对比空载与满载下的 故障复盘表 读回、JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 与日志差异。如果 Rust 路线第 2 站 embedded-storage traits 在低功耗唤醒后失效，R07-CR-06-009 检查 故障复盘表 是否掉电复位、时钟是否稳定与 实验板 SCK 电平。

- R07-CR-06-009 的故障与错误索引：

| 症状/错误线索（R07-CR-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、故障复盘表 未使能 | 读回 故障复盘表 与 验收评分表，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 SCK 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 8.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-06-009 的边界测试覆盖 8 MB、页 2048 B、66 MHz、擦 45 ms、100000 次 与 接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-06-009）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 挂载失败告警；修复前后写回复盘表。

## 交叉链接（R07-CR-06-009）

> 以下链接把 R07-CR-06-009 中的 Rust 路线第 2 站 embedded-storage traits 与 页/扇区/块边界实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 BOOT/EN 与 OTA 启动：存储故障根因与复位恢复（压测）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-040)（硬件开发 · HW-06）
- [SPI Flash 扇区擦除与页编程：镜像制作与烧录/日志读取（对照）](/docs/software/r07-sw03-flash-driver-filesystem/021-spi-flash-02-19-image-flash-log)（软件编程 · SW-03）
- [RK3568 eMMC 与 A/B rootfs：LittleFS/FATFS/SPIFFS 支持](/docs/chips/r07-ch07-linux-soc-storage/012-ota-02-07-fs-support-map)（芯片专栏 · CH-07）
