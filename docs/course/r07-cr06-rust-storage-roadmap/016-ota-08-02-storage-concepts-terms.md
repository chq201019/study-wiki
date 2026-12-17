---
category: course
description: Rust 路线项目 2 安全 OTA Bootloader的存储概念与术语表：面向 CR-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-06-016）。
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
- topic/powerloss
- powerloss
- topic/secure
- secure
- platform/course
- new
title: Rust 路线项目 2 安全 OTA Bootloader：存储概念与术语表（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线项目 2 安全 OTA Bootloader：存储概念与术语表（掉电）

> 阅读提示：R07-CR-06-016 属于 课程路线 · CR-06「Rust 系统与嵌入式路线之文件/存储/OTA：std::fs、嵌入式存储 trait、固件升级项目」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-CR-06-016 索引：storage-concepts-terms；存储概念与术语表；掉电；Rust 路线项目 2 安全 OTA Bootloader；接线检查表；故障复盘表；完成掉电测试 100 次；创建第一个 Flash 读写实验；实验板 CS；掉电测试触发；验收未通过；c8d2d9583367；校验 f90fbfc00a3dc7120570f315；指纹 b89c32c21e59fb63ba2cf717。 0xf90fbfc00a3dc7120570f315 0xb89c32c21e59fb63ba2cf717 0xc8d2d9583367 0xf90fbfc00a3dc8d2d9。

## 知识点 1：存储概念与术语表落点：Rust 路线项目 2 安全 OTA Bootloader判定口径（R07-CR-06-016）

R07-CR-06-016 面向 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，以 3.3 V 供电与 故障复盘表 状态为起判条件，与 验收未通过 的恢复路径一并检查。R07-CR-06-016 针对 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 300 KB、0.099989 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-CR-06-016；对象：Rust 路线项目 2 安全 OTA Bootloader（CR-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：MCUboot 风格 A/B 升级、SHA-256、回滚、串口 DFU，Rust 2024 edition。
- 目标模式：掉电；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、接线检查表 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CR-06-016）。

- R07-CR-06-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线项目 2 安全 OTA Bootloader（CR-06）：MCUboot 风格 A/B 升级、SHA-256、回滚、串口 DFU，Rust 2024 edition |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 接线检查表 与 故障复盘表；接口调用 完成掉电测试 100 次 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 CS；中断/事件 掉电测试触发 |
| F5 异常与边界 | 验收未通过；挂载失败告警 |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-06-016 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：存储概念与术语表与故障复盘表（R07-CR-06-016）

R07-CR-06-016 面向 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，先量 3.3 V 供电、共地与 实验板 CS 电平，修复后追加一条回归测试。对 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，R07-CR-06-016，先量 3.3 V 供电、共地与 实验板 CS 电平，恢复后按同一组用例回归。

- R07-CR-06-016 的故障与错误索引：

| 症状/错误线索（R07-CR-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、接线检查表 未使能 | 读回 接线检查表 与 故障复盘表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 验收未通过 | 页边界/写保护/超时配置或介质错误 | 查 掉电测试触发 事件计数、实验板 CS 波形与 完成掉电测试 100 次 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-06-016 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 验收未通过 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-06-016）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 验收未通过 与 挂载失败告警；修复前后写回复盘表。

## 知识点 3：台架复核：Rust 路线项目 2 安全 OTA Bootloader的存储概念与术语表（R07-CR-06-016）

就 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表 而言，R07-CR-06-016，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表 在 R07-CR-06-016 里，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，不把计算值冒充实测波形。

- R07-CR-06-016 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CR-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 验收未通过 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CR-06-016 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 CS 与 故障复盘表。

## 知识点 4：存储概念与术语表背后的接线检查表与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-CR-06-016）

在 掉电 场景，R07-CR-06-016 把 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。从 接线检查表 位域看，R07-CR-06-016 将 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表 归因于接口模式、块保护位与 故障复盘表 使能位三项。

- 平台事实（R07-CR-06-016）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-06-016）：Rust 路线项目 2 安全 OTA Bootloader 须同时核对 实验板 CS、接线检查表 与 故障复盘表 的读回条件。
- 公式展开（R07-CR-06-016）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CR-06-016 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CR-06-016 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-06-016） | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust 路线项目 2 安全 OTA Bootloader 数据手册为准 |

- R07-CR-06-016 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-06-016） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：存储概念与术语表选型：Rust 路线项目 2 安全 OTA Bootloader的替代与边界（R07-CR-06-016）

R07-CR-06-016 针对 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。对照实验 R07-CR-06-016 显示，Rust 路线项目 2 安全 OTA Bootloader 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-CR-06-016 的跨平台与替代方案对照：

| 对照维度（R07-CR-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 完成掉电测试 100 次 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、掉电测试触发 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-06-016 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 完成掉电测试 100 次 与 验收未通过。

- 兼容提醒（R07-CR-06-016）：核对 实验板 CS 复用、接线检查表/故障复盘表 位域与 掉电测试触发 语义，升级后按同一组用例重跑。

## 知识点 6：从接线检查表到完成掉电测试 100 次：Rust 路线项目 2 安全 OTA Bootloader配置（R07-CR-06-016）

R07-CR-06-016 面向 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，先执行 完成掉电测试 100 次 完成最小初始化，将结果写入验收记录与归档。在 R07-CR-06-016 中，Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，先执行 完成掉电测试 100 次 完成最小初始化，失败时按 验收未通过 分支记录现场。

- 可复现步骤（R07-CR-06-016）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-06-016 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 接线检查表、故障复盘表，调用 完成掉电测试 100 次 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 实验板 CS 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-06-016 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 验收未通过 对应异常，确认 掉电测试触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-06-016）。

- 主代码示例（R07-CR-06-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R07-CR-06-016 | Rust 路线项目 2 安全 OTA Bootloader | 存储概念与术语表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=故障复盘表 pin=实验板 CS irq=掉电测试触发；完成掉电测试 100 次 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：验收未通过 / 挂载失败告警；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-R07-CR-06-016.json", b'{"cid":"R07-CR-06-016","pages":%d}' % pages)
    print("R07-CR-06-016", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "掉电测试触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-06-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-06-016 台架/跟踪检查：Rust 路线项目 2 安全 OTA Bootloader / 存储概念与术语表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；接线检查表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 故障复盘表 状态位、验收未通过 与 挂载失败告警，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CR-06-016 batch=CR-06 topic=ota pin=实验板 CS irq=掉电测试触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例 R07-CR-06-016：掉电 验证中 Rust 路线项目 2 安全 OTA Bootloader 触发“验收未通过”；现场先量 3.3 V 与 实验板 CS，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 观察 掉电测试触发 与日志，读回 接线检查表 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 7：Rust 路线项目 2 安全 OTA Bootloader放行清单与维护要点（R07-CR-06-016）

按 R07-CR-06-016 的记录，Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。按 R07-CR-06-016 的记录，Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-CR-06-016 交付前逐项勾选：
- [ ] 确认 Rust 路线项目 2 安全 OTA Bootloader 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-06-016 已归档。
- [ ] 核对 R07-CR-06-016 的 实验板 CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 故障复盘表，确认 完成掉电测试 100 次 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-06-016 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-06-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-06-016）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线项目 2 安全 OTA Bootloader 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CR-06-016）

> 以下链接把 R07-CR-06-016 中的 Rust 路线项目 2 安全 OTA Bootloader 与 存储概念与术语表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB 读卡器桥接与供电：SDIO/SPI 卡接口与上拉（校验）](/docs/hardware/r07-hw07-external-usb-storage/133-sdcard-03-06-sdio-pullup)（硬件开发 · HW-07）
- [fio 块设备性能剖析：POSIX/stdio 文件 API 与错误处理（清单）](/docs/software/r07-sw07-storage-test-debug-perf/022-sdcard-07-01-posix-file-api)（软件编程 · SW-07）
- [STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（校验）](/docs/chips/r07-ch01-stm32-storage/021-spi-flash-03-11-wp-rdp-option-byte)（芯片专栏 · CH-01）
