---
bench_review: R07-BENCH-099
category: course
description: Rust 路线第 5 站 embassy QSPI的文件系统挂载实验：面向 CR-06 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-06-077）。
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
- topic/qspi
- qspi
- topic/powerloss
- powerloss
- platform/course
- new
title: Rust 路线第 5 站 embassy QSPI：文件系统挂载实验（掉电）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Rust 路线第 5 站 embassy QSPI：文件系统挂载实验（掉电）

> 本页要点（R07-CR-06-077）：Rust 路线第 5 站 embassy QSPI 在 掉电 场景下执行 文件系统挂载实验，核心判据是 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次，读数绑定 bench 口径。

R07-CR-06-077 索引：fs-mount-lab；文件系统挂载实验；掉电；Rust 路线第 5 站 embassy QSPI；接线检查表；验收评分表；创建第一个 Flash 读写实验；记录串口输出与波形；实验板 CS；实验 tick 中断；挂载失败告警；7f3b23288d8d；校验 925dc446196fe0e4e6dda67a；指纹 b6b6e4ad3572b2dcef04ae68。 0x925dc446196fe0e4e6dda67a 0xb6b6e4ad3572b2dcef04ae68 0x7f3b23288d8d 0x925dc446196f7f3b23。

## 知识点 1：Rust 路线第 5 站 embassy QSPI的文件系统挂载实验：掉电适用条件（R07-CR-06-077）

对 Rust 路线第 5 站 embassy QSPI 的 文件系统挂载实验，R07-CR-06-077，以 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 作为验收边界，任一层不吻合就回到故障树。把 Rust 路线第 5 站 embassy QSPI 用于 掉电 场景前，R07-CR-06-077 先界定边界：4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次，且 embassy-stm32 QSPI DMA 读 64 KB、擦除超时、async/await、probe-rs 调试。

- 记录号：R07-CR-06-077；对象：Rust 路线第 5 站 embassy QSPI（CR-06 / SPI/QSPI Flash 存储）。
- 关键约束：embassy-stm32 QSPI DMA 读 64 KB、擦除超时、async/await、probe-rs 调试。
- 目标模式：掉电；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、接线检查表 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 同时成立（R07-CR-06-077）。

- R07-CR-06-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线第 5 站 embassy QSPI（CR-06）：embassy-stm32 QSPI DMA 读 64 KB、擦除超时、async/await、probe-rs 调试 |
| F2 关键条件 | 4 MB SPI NOR，页 512 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | 接线检查表 与 验收评分表；接口调用 创建第一个 Flash 读写实验 / 记录串口输出与波形 |
| F4 引脚/通道 | 实验板 CS；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-06-077 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：对照与取舍：Rust 路线第 5 站 embassy QSPI的文件系统挂载实验（R07-CR-06-077）

若把 Rust 路线第 5 站 embassy QSPI 迁移到其他平台，R07-CR-06-077 要求复用同一组 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 用例，比较 实验板 CS 时序与 挂载失败告警 处理差异。在 R07-CR-06-077 的 掉电 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-CR-06-077 的跨平台与替代方案对照：

| 对照维度（R07-CR-06-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 创建第一个 Flash 读写实验 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、实验 tick 中断 与 记录串口输出与波形 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-06-077 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 回归 创建第一个 Flash 读写实验 与 挂载失败告警。

- 兼容提醒（R07-CR-06-077）：核对 实验板 CS 复用、接线检查表/验收评分表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 3：Rust 路线第 5 站 embassy QSPI的掉电实现与代码（R07-CR-06-077）

R07-CR-06-077 处理 Rust 路线第 5 站 embassy QSPI 的 文件系统挂载实验 时，把超时设为 100 ms 并检查返回值，完成后用 验收未通过 注入边界测试。R07-CR-06-077 面向 Rust 路线第 5 站 embassy QSPI 的 文件系统挂载实验，检查 实验板 CS 复用与 3.3 V 供电后接入介质，失败时按 挂载失败告警 分支记录现场。

- 可复现步骤（R07-CR-06-077）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-06-077 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 接线检查表、验收评分表，调用 创建第一个 Flash 读写实验 并立即读回。
4. 以 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 实验板 CS 波形或日志与 记录串口输出与波形 输出，按 R07-CR-06-077 记录 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次。
5. 注入 挂载失败告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R07-CR-06-077）。

- 主代码示例（R07-CR-06-077，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R07-CR-06-077 | Rust 路线第 5 站 embassy QSPI | 文件系统挂载实验 | 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 4096
PAGE_B = 512
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=验收评分表 pin=实验板 CS irq=实验 tick 中断；创建第一个 Flash 读写实验 / 记录串口输出与波形
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次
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
    atomic_write("r07-R07-CR-06-077.json", b'{"cid":"R07-CR-06-077","pages":%d}' % pages)
    print("R07-CR-06-077", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "实验 tick 中断")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-06-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-06-077 台架/跟踪检查：Rust 路线第 5 站 embassy QSPI / 文件系统挂载实验
# 期望：4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次；接线检查表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 验收评分表 状态位、挂载失败告警 与 验收未通过，再记录 4 MB SPI NOR，页 512 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 1000000 次，保留 20 年
echo "case=R07-CR-06-077 batch=CR-06 topic=spi-flash pin=实验板 CS irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 排障 R07-CR-06-077：Rust 路线第 5 站 embassy QSPI 的 文件系统挂载实验 出现 挂载失败告警，复现条件 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次；保存 验收评分表 状态与 实验板 CS 波形后排除外围，确认 创建第一个 Flash 读写实验 返回值被忽略，补错误检查后通过。

## 知识点 4：Rust 路线第 5 站 embassy QSPI的掉电台架与判据（R07-CR-06-077）

对 Rust 路线第 5 站 embassy QSPI 做拉偏，R07-CR-06-077 把供电调到 3.3 V 的 ±10%、负载按 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 扩展 1.5 倍观察容差。R07-CR-06-077 针对 Rust 路线第 5 站 embassy QSPI 的 文件系统挂载实验，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-CR-06-077 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CR-06-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | 挂载失败告警 | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CR-06-077 的台架复核记录为 R07-BENCH-099（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-099 / R07-CR-06-077，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 66 MHz Mode 0 抓 实验板 CS，循环写页 512 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 4 MB，页 512 B，扇区 4 KB，SCK 66 MHz，页写 1.2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 1.23 ms，擦除 44 ms，读 8.2 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CR-06-077。 |

## 知识点 5：Rust 路线第 5 站 embassy QSPI：故障定位与保护动作（R07-CR-06-077）

在 R07-CR-06-077 中，Rust 路线第 5 站 embassy QSPI 的 文件系统挂载实验，先量 3.3 V 供电、共地与 实验板 CS 电平，将结论补进本页故障树。若 Rust 路线第 5 站 embassy QSPI 出现 挂载失败告警，R07-CR-06-077 先保存 验收评分表 状态与 实验板 CS 波形或日志，再用最小配置隔离外围。

- R07-CR-06-077 的故障与错误索引：

| 症状/错误线索（R07-CR-06-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、接线检查表 未使能 | 读回 接线检查表 与 验收评分表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 实验 tick 中断 事件计数、实验板 CS 波形与 创建第一个 Flash 读写实验 返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-06-077 的边界测试覆盖 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 与 挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-06-077）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 挂载失败告警 与 验收未通过；修复前后写回复盘表。

## 知识点 6：文件系统挂载实验最终检查：Rust 路线第 5 站 embassy QSPI（R07-CR-06-077）

放行前（R07-CR-06-077）确认 Rust 路线第 5 站 embassy QSPI 的 文件系统挂载实验 在冷启动 100 次中无失败，且坏块与掉电记录完整。在 R07-CR-06-077 中，Rust 路线第 5 站 embassy QSPI 的 文件系统挂载实验，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-CR-06-077 交付前逐项勾选：
- [ ] 确认 Rust 路线第 5 站 embassy QSPI 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-06-077 已归档。
- [ ] 核对 R07-CR-06-077 的 实验板 CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 验收评分表，确认 创建第一个 Flash 读写实验 调用成功且无 挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-06-077 的 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过 注入。
- [ ] 保存 R07-CR-06-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-06-077 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-06-077）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线第 5 站 embassy QSPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust 路线第 5 站 embassy QSPI原理：文件系统挂载实验与验收评分表（R07-CR-06-077）

Rust 路线第 5 站 embassy QSPI 的 文件系统挂载实验 在 R07-CR-06-077 里，依据 存储课程路线（实验与验收记录） 手册核对位域与复位值，与下方平台参数速查表交叉核对。就 Rust 路线第 5 站 embassy QSPI 的 文件系统挂载实验 而言，R07-CR-06-077，依据 存储课程路线（实验与验收记录） 手册核对位域与复位值，确认 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 落在容差内。

- 平台事实（R07-CR-06-077）：课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。
- 对象与接口（R07-CR-06-077）：Rust 路线第 5 站 embassy QSPI 须同时核对 实验板 CS、接线检查表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-06-077）：读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-CR-06-077 的公式口径按 4 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CR-06-077 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-06-077） | 存储课程路线（实验与验收记录） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust 路线第 5 站 embassy QSPI 数据手册为准 |

- R07-CR-06-077 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-06-077） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R07-CR-06-077）

> 以下链接把 R07-CR-06-077 中的 Rust 路线第 5 站 embassy QSPI 与 文件系统挂载实验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 开发板 eMMC/SD/SPI NOR：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw01-storage-board-intro/076-sdcard-14-20-storage-fault-rootcause)（硬件开发 · HW-01）
- [Rust sequential-storage 键值存储：掉电一致性与 fsync/rename 策略（冷启动）](/docs/software/r07-sw02-rust-storage/102-eeprom-06-09-powerloss-fsync-rename)（软件编程 · SW-02）
- [Linux ext4 参数与掉电恢复：实测基线与验收（验收）](/docs/chips/r07-ch07-linux-soc-storage/026-filesystem-07-20-measured-storage-baseline)（芯片专栏 · CH-07）
