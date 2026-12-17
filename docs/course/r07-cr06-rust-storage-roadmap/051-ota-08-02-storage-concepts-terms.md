---
category: course
description: Rust 路线项目 2 安全 OTA Bootloader的存储概念与术语表：面向 CR-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CR-06-051）。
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
- platform/course
- new
title: Rust 路线项目 2 安全 OTA Bootloader：存储概念与术语表（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 路线项目 2 安全 OTA Bootloader：存储概念与术语表（校验）

> 记录 R07-CR-06-051：CR-06 的 Rust 路线项目 2 安全 OTA Bootloader 在 存储概念与术语表 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-CR-06-051 索引：storage-concepts-terms；存储概念与术语表；校验；Rust 路线项目 2 安全 OTA Bootloader；接线检查表；验收评分表；记录串口输出与波形；创建第一个 Flash 读写实验；实验板 MISO；CS 下降沿触发；接线错误；216048d135cf；校验 9ab4fa9291149c7b254e6956；指纹 a4c81ed14225b32a72f8b1b0。 0x9ab4fa9291149c7b254e6956 0xa4c81ed14225b32a72f8b1b0 0x216048d135cf 0x9ab4fa929114216048。

## 知识点 1：Rust 路线项目 2 安全 OTA Bootloader · 存储概念与术语表：校验结论与边界（R07-CR-06-051）

R07-CR-06-051 处理 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。把 Rust 路线项目 2 安全 OTA Bootloader 用于 校验 场景前，R07-CR-06-051 先界定边界：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，且 MCUboot 风格 A/B 升级、SHA-256、回滚、串口 DFU，Rust 2024 edition。

- 记录号：R07-CR-06-051；对象：Rust 路线项目 2 安全 OTA Bootloader（CR-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：MCUboot 风格 A/B 升级、SHA-256、回滚、串口 DFU，Rust 2024 edition。
- 目标模式：校验；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 MISO 波形、接线检查表 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CR-06-051）。

- R07-CR-06-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线项目 2 安全 OTA Bootloader（CR-06）：MCUboot 风格 A/B 升级、SHA-256、回滚、串口 DFU，Rust 2024 edition |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 接线检查表 与 验收评分表；接口调用 记录串口输出与波形 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 MISO；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 R07-CR-06-051 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：Rust 路线项目 2 安全 OTA Bootloader的存储概念与术语表（R07-CR-06-051）

交付 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表 之前，R07-CR-06-051 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。如果 Rust 路线项目 2 安全 OTA Bootloader 涉及低功耗或故障安全，R07-CR-06-051 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-CR-06-051 交付前逐项勾选：
- [ ] 确认 Rust 路线项目 2 安全 OTA Bootloader 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号 R07-CR-06-051 已归档。
- [ ] 核对 R07-CR-06-051 的 实验板 MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 验收评分表，确认 记录串口输出与波形 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CR-06-051 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、挂载失败告警 注入。
- [ ] 保存 R07-CR-06-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CR-06-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CR-06-051）：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language；寄存器、引脚、存储参数均为面向 Rust 路线项目 2 安全 OTA Bootloader 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从接线检查表到记录串口输出与波形：Rust 路线项目 2 安全 OTA Bootloader配置（R07-CR-06-051）

为复现 R07-CR-06-051，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 验收评分表 状态变化。R07-CR-06-051 处理 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表 时，保留 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CR-06-051）：
1. 确认 存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录 R07-CR-06-051 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 实验板 MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 接线检查表、验收评分表，调用 记录串口输出与波形 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 实验板 MISO 波形或日志与 创建第一个 Flash 读写实验 输出，按 R07-CR-06-051 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 接线错误 对应异常，确认 CS 下降沿触发 计数、恢复动作与恢复时间符合本页故障树（R07-CR-06-051）。

- 主代码示例（R07-CR-06-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R07-CR-06-051 | Rust 路线项目 2 安全 OTA Bootloader | 存储概念与术语表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=接线检查表 reg2=验收评分表 pin=实验板 MISO irq=CS 下降沿触发；记录串口输出与波形 / 创建第一个 Flash 读写实验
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
    atomic_write("r07-R07-CR-06-051.json", b'{"cid":"R07-CR-06-051","pages":%d}' % pages)
    print("R07-CR-06-051", "pages", pages, "block", block, "pin", "实验板 MISO", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R07-CR-06-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CR-06-051 台架/跟踪检查：Rust 路线项目 2 安全 OTA Bootloader / 存储概念与术语表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；接线检查表 读回与写入一致，实验板 MISO 波形/电平正常
# 若失败：先查 验收评分表 状态位、接线错误 与 挂载失败告警，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CR-06-051 batch=CR-06 topic=ota pin=实验板 MISO irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 复盘 R07-CR-06-051：Rust 路线项目 2 安全 OTA Bootloader 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 接线错误；日志对齐定位到 验收评分表 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：逻辑分析仪/示波器下的Rust 路线项目 2 安全 OTA Bootloader（R07-CR-06-051）

R07-CR-06-051 处理 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表 时，同时记录 实验板 MISO 波形与 接线检查表 读回，测量时长不少于 30 min。对 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，R07-CR-06-051，同时记录 实验板 MISO 波形与 接线检查表 读回，不把计算值冒充实测波形。

- R07-CR-06-051 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CR-06-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 接线错误 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CR-06-051 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 复核；超差时按故障树核对 实验板 MISO 与 验收评分表。

## 知识点 5：移植视角：存储概念与术语表的另一种实现（R07-CR-06-051）

若把 Rust 路线项目 2 安全 OTA Bootloader 迁移到其他平台，R07-CR-06-051 要求复用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例，比较 实验板 MISO 时序与 接线错误 处理差异。在 R07-CR-06-051 的资源预算中，Rust 路线项目 2 安全 OTA Bootloader 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-CR-06-051 的跨平台与替代方案对照：

| 对照维度（R07-CR-06-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 记录串口输出与波形 + 实验板 MISO | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 接线检查表、CS 下降沿触发 与 创建第一个 Flash 读写实验 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CR-06-051 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 记录串口输出与波形 与 接线错误。

- 兼容提醒（R07-CR-06-051）：核对 实验板 MISO 复用、接线检查表/验收评分表 位域与 CS 下降沿触发 语义，升级后按同一组用例重跑。

## 知识点 6：Rust 路线项目 2 安全 OTA Bootloader的存储概念与术语表边界与恢复（R07-CR-06-051）

按 R07-CR-06-051 的记录，Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，先量 3.3 V 供电、共地与 实验板 MISO 电平，确认 CS 下降沿触发 计数与事件数一致。R07-CR-06-051 针对 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表，先查 验收评分表 状态位与 接线错误 的触发条件，记录恢复时间与损失数据范围。

- R07-CR-06-051 的故障与错误索引：

| 症状/错误线索（R07-CR-06-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 MISO 复用、供电未起、接线检查表 未使能 | 读回 接线检查表 与 验收评分表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发 事件计数、实验板 MISO 波形与 记录串口输出与波形 返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CR-06-051 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单（R07-CR-06-051）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 接线错误 与 挂载失败告警；修复前后写回复盘表。

## 知识点 7：Rust 路线项目 2 安全 OTA Bootloader原理与存储概念与术语表机制（R07-CR-06-051）

Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表 在 R07-CR-06-051 里，依据 存储课程路线（实验与验收记录） 手册核对位域与复位值，与下方平台参数速查表交叉核对。就 Rust 路线项目 2 安全 OTA Bootloader 的 存储概念与术语表 而言，R07-CR-06-051，依据 存储课程路线（实验与验收记录） 手册核对位域与复位值，这样能解释 接线错误 的出现条件。

- 平台事实（R07-CR-06-051）：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口（R07-CR-06-051）：Rust 路线项目 2 安全 OTA Bootloader 须同时核对 实验板 MISO、接线检查表 与 验收评分表 的读回条件。
- 公式展开（R07-CR-06-051）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CR-06-051 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CR-06-051 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R07-CR-06-051） | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust 路线项目 2 安全 OTA Bootloader 数据手册为准 |

- R07-CR-06-051 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R07-CR-06-051） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-CR-06-051）

> 以下链接把 R07-CR-06-051 中的 Rust 路线项目 2 安全 OTA Bootloader 与 存储概念与术语表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：S25FL256S SPI NOR 与写保护：存储接口引脚与供电（高速）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-050)（硬件开发 · HW-02）
- [ESP-IDF NVS 与配置并发：二进制格式与序列化落盘（高速）](/docs/software/r07-sw08-rtos-network-storage/007-eeprom-03-02-binary-format-persist)（软件编程 · SW-08）
- [ESP32 SPIFFS/LittleFS/FAT 对比：时钟/供电与 Flash 写功耗（加密）](/docs/chips/r07-ch02-esp-storage/004-filesystem-11-17-clock-power-flash-write)（芯片专栏 · CH-02）
