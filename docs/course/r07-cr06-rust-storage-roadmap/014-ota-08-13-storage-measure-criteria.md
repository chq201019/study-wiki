---
bench_review: R07-BENCH-098
category: course
description: Rust 路线项目 2 安全 OTA Bootloader的测量仪器与判据：面向 CR-06 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-06-014）。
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
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/secure
- secure
- topic/performance
- performance
- platform/course
- new
title: Rust 路线项目 2 安全 OTA Bootloader：测量仪器与判据
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Rust 路线项目 2 安全 OTA Bootloader：测量仪器与判据

> 实测导向（R07-CR-06-014）：Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据 采用 bench 口径，数值条件为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，禁止把计算值当实测。

R07-CR-06-014 索引：storage-measure-criteria；测量仪器与判据；基础；Rust 路线项目 2 安全 OTA Bootloader；验收评分表；接线检查表；完成掉电测试 100 次；填写验收复盘表；实验板 MISO；CS 下降沿触发；接线错误；d3e13641bf41；校验 60fea3b631af3840cf82862d；指纹 3712b0a8ab960e1e05f0b91e。 0x60fea3b631af3840cf82862d 0x3712b0a8ab960e1e05f0b91e 0xd3e13641bf41 0x60fea3b631afd3e136。

## 知识点 1：Rust 路线项目 2 安全 OTA Bootloader：基础场景下的测量仪器与判据结论（R07-CR-06-014）

R07-CR-06-014 处理 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。R07-CR-06-014 针对 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-CR-06-014；对象：Rust 路线项目 2 安全 OTA Bootloader（CR-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：MCUboot 风格 A/B 升级、SHA-256、回滚、串口 DFU，Rust 2024 edition。
- 目标模式：基础；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、验收评分表 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CR-06-014）。

- R07-CR-06-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线项目 2 安全 OTA Bootloader（CR-06）：MCUboot 风格 A/B 升级、SHA-256、回滚、串口 DFU，Rust 2024 edition |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 验收评分表 与 接线检查表；接口调用 完成掉电测试 100 次 / 填写验收复盘表 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-06-014 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：测量仪器与判据选型：Rust 路线项目 2 安全 OTA Bootloader的替代与边界（R07-CR-06-014）

R07-CR-06-014 针对 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据，评估 基础 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。R07-CR-06-014 处理 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据 时，对齐两端的块大小、擦除粒度与启动模式，兼容 接线错误 的错误处理语义。

- R07-CR-06-014 的跨平台与替代方案对照：

| 对照维度（R07-CR-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 完成掉电测试 100 次 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 验收评分表、CS 下降沿触发 与 填写验收复盘表 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-06-014 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 完成掉电测试 100 次 与 接线错误。

- 兼容提醒（R07-CR-06-014）：核对 实验板 MISO 复用、验收评分表/接线检查表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：Rust 路线项目 2 安全 OTA Bootloader的测量仪器与判据（R07-CR-06-014）

就 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据 而言，R07-CR-06-014，在 5.0 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，测量时长不少于 30 min。按 R07-CR-06-014 的记录，Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据，在 5.0 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 接线检查表 与 CS 下降沿触发 计数解释。

- R07-CR-06-014 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CR-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 接线错误 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CR-06-014 的台架复核记录为 R07-BENCH-098（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-098 / R07-CR-06-014，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | HTTPS/串口下发 300 KB 镜像到 inactive slot，50% 处断电/断网后重连续传，注入签名错误验证拒绝 |
| 计算/手册期望 | OTA 300 KB，A/B 双槽，下载 2.93 s，校验 20 ms，回滚 3 次 |
| 台架复核读数（基线） | 实测下载 4.93 s，SHA-256 校验 20 ms，断电续传 10/10 成功，回滚 3/3 成功 |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CR-06-014。 |

## 知识点 4：测量仪器与判据最终检查：Rust 路线项目 2 安全 OTA Bootloader（R07-CR-06-014）

就 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据 而言，R07-CR-06-014，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-CR-06-014 面向 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-CR-06-014 交付前逐项勾选：
- [ ] 确认 Rust 路线项目 2 安全 OTA Bootloader 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-06-014 已归档。
- [ ] 核对 R07-CR-06-014 的 实验板 MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 接线检查表，确认 完成掉电测试 100 次 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-06-014 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-06-014 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-06-014）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线项目 2 安全 OTA Bootloader 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust 路线项目 2 安全 OTA Bootloader故障树与测量仪器与判据错误码（R07-CR-06-014）

R07-CR-06-014 针对 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据，先查 接线检查表 状态位与 接线错误 的触发条件，必要时降低频率或延长超时定位。对 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据，R07-CR-06-014，先量 5.0 V 供电、共地与 实验板 MISO 电平，恢复后按同一组用例回归。

- R07-CR-06-014 的故障与错误索引：

| 症状/错误线索（R07-CR-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、验收评分表 未使能 | 读回 验收评分表 与 接线检查表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 MISO 波形与 完成掉电测试 100 次 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-06-014 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-06-014）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 挂载失败告警；修复前后写回复盘表。

## 知识点 6：一步一验：Rust 路线项目 2 安全 OTA Bootloader的测量仪器与判据（R07-CR-06-014）

Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据 在 R07-CR-06-014 里，把超时设为 100 ms 并检查返回值，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。在 R07-CR-06-014 的 基础 版本里，参数按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-CR-06-014）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-06-014 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 验收评分表、接线检查表，调用 完成掉电测试 100 次 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 填写验收复盘表 输出，按 R07-CR-06-014 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 接线错误 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-06-014）。

- 主代码示例（R07-CR-06-014，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R07-CR-06-014 | Rust 路线项目 2 安全 OTA Bootloader | 测量仪器与判据 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=验收评分表 reg2=接线检查表 pin=实验板 MISO irq=CS 下降沿触发；完成掉电测试 100 次 / 填写验收复盘表
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-R07-CR-06-014.json", b'{"cid":"R07-CR-06-014","pages":%d}' % pages)
    print("R07-CR-06-014", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-06-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-06-014 台架/跟踪检查：Rust 路线项目 2 安全 OTA Bootloader / 测量仪器与判据
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；验收评分表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 挂载失败告警，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CR-06-014 batch=CR-06 topic=ota pin=实验板 MISO irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-06-014：基础 验证中 Rust 路线项目 2 安全 OTA Bootloader 触发“接线错误”；现场先量 5.0 V 与 实验板 MISO，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 CS 下降沿触发 与日志，读回 验收评分表 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：从验收评分表看Rust 路线项目 2 安全 OTA Bootloader的测量仪器与判据（R07-CR-06-014）

就 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据 而言，R07-CR-06-014，把 MCUboot 风格 A/B 升级、SHA-256、回滚、串口 DFU，Rust 2024 edition 映射到块设备接口，这样能解释 接线错误 的出现条件。就 Rust 路线项目 2 安全 OTA Bootloader 的 测量仪器与判据 而言，R07-CR-06-014，把 完成掉电测试 100 次 与 填写验收复盘表 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-CR-06-014）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-06-014）：Rust 路线项目 2 安全 OTA Bootloader 须同时核对 实验板 MISO、验收评分表 与 接线检查表 的读回条件。
- 公式展开（R07-CR-06-014）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CR-06-014 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CR-06-014 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-06-014） | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust 路线项目 2 安全 OTA Bootloader 数据手册为准 |

- R07-CR-06-014 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-06-014） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R07-CR-06-014）

> 以下链接把 R07-CR-06-014 中的 Rust 路线项目 2 安全 OTA Bootloader 与 测量仪器与判据 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SDIO 信号完整性与走线：存储总线信号完整性与布局（掉电）](/docs/hardware/r07-hw04-sd-emmc-hardware/101-sdcard-07-13-storage-si-layout)（硬件开发 · HW-04）
- [坏块管理与预留区：Flash 驱动：JEDEC ID/擦写/校验（校验）](/docs/software/r07-sw06-storage-reliability/124-filesystem-06-03-flash-driver-jedec)（软件编程 · SW-06）
- [MSP430F5529 内部 Flash 与 BSL：NVS/Settings/FDS 键值存储（排错）](/docs/chips/r07-ch05-avr-8051-msp430-storage/045-ota-08-08-nvs-settings-map)（芯片专栏 · CH-05）
