---
category: course
description: Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘：面向 CR-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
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
title: Linux 路线第 6 站 A/B rootfs 升级：学习计划与复盘（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线第 6 站 A/B rootfs 升级：学习计划与复盘（排错）

> 适用边界：讨论 Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘，OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

 索引：study-plan-review；学习计划与复盘；排错；Linux 路线第 6 站 A/B rootfs 升级；实验记录表；验收评分表；完成掉电测试 100 次；创建第一个 Flash 读写实验；实验板 CS；CS 下降沿触发；挂载失败告警；d7948f5c3a5c；校验 25d8618ba4db58c625b6b212；指纹 f0e20945a4e2315ac7afad4f。0x25d8618ba4db58c625b6b212 0xf0e20945a4e2315ac7afad4f 0xd7948f5c3a5c 0x25d8618ba4dbd7948f。

## 知识点 1：边界先行：Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘

Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘在里，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次作为验收边界，任一层不吻合就回到故障树。Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。

- 记录号：；对象：Linux 路线第 6 站 A/B rootfs 升级（CR-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：RAUC/swupdate bundle 200 MB，根分区 A/B 各 1 GB，签名校验，切换 3 min，失败回退。
- 目标模式：排错；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 CS 波形、实验记录表读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线第 6 站 A/B rootfs 升级（CR-07）：RAUC/swupdate bundle 200 MB，根分区 A/B 各 1 GB，签名校验，切换 3 min，失败回退 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | 实验记录表与验收评分表；接口调用完成掉电测试 100 次 / 创建第一个 Flash 读写实验 |
| F4 引脚/通道 | 实验板 CS；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 挂载失败告警；验收未通过 |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 路线第 6 站 A/B rootfs 升级接线、配置与代码

接线前在中用万用表确认 3.3 V 极性与共地、实验板 CS 无短路，再上电执行完成掉电测试 100 次初始化。Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘在里，按排错模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-07 基线与 2026-12-17 资料版本。
2. 核对实验板 CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入实验记录表、验收评分表，调用完成掉电测试 100 次并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存实验板 CS 波形或日志与创建第一个 Flash 读写实验输出，按记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入挂载失败告警对应异常，确认 CS 下降沿触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | Linux 路线第 6 站 A/B rootfs 升级 | 学习计划与复盘 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 300
PAGE_B = 4096
BLOCK_B = 4096
TIMEOUT_MS = 100

def storage_step():
    # reg=实验记录表 reg2=验收评分表 pin=实验板 CS irq=CS 下降沿触发；完成掉电测试 100 次 / 创建第一个 Flash 读写实验
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：挂载失败告警 / 验收未通过；条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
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
    atomic_write("r07-.json", b'{"cid":"","pages":%d}' % pages)
    print("", "pages", pages, "block", block, "pin", "实验板 CS", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：Linux 路线第 6 站 A/B rootfs 升级 / 学习计划与复盘
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；实验记录表 读回与写入一致，实验板 CS 波形/电平正常
# 若失败：先查 验收评分表 状态位、挂载失败告警 与 验收未通过，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=CR-07 topic=ota pin=实验板 CS irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 案例：排错验证中 Linux 路线第 6 站 A/B rootfs 升级触发“挂载失败告警”；现场先量 3.3 V 与实验板 CS，再用课程实验记录表 + 示波器/逻辑分析仪 + 开发板观察 CS 下降沿触发与日志，读回实验记录表发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 3：Linux 路线第 6 站 A/B rootfs 升级跨平台对照与选型

就 Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘而言，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。处理 Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘时，把实验记录表、验收评分表位域做成兼容矩阵，升级 SDK 后复跑关键路径。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 完成掉电测试 100 次 + 实验板 CS | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 实验记录表、CS 下降沿触发与创建第一个 Flash 读写实验语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归完成掉电测试 100 次与挂载失败告警。

- 兼容提醒：核对实验板 CS 复用、实验记录表/验收评分表位域与 CS 下降沿触发语义，升级后按同一组用例重跑。

## 知识点 4：Linux 路线第 6 站 A/B rootfs 升级的排错证据链与复盘

面向后续维护，在文档中写明实验记录表的敏感位、实验板 CS 的复用冲突与挂载失败告警的恢复步骤。量产前复核 Linux 路线第 6 站 A/B rootfs 升级，建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- 交付前逐项勾选：
- [ ] 确认 Linux 路线第 6 站 A/B rootfs 升级型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与验收评分表，确认完成掉电测试 100 次调用成功且无挂载失败告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成排错边界测试：3.3 V 拉偏、满盘/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 Linux 路线第 6 站 A/B rootfs 升级的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的Linux 路线第 6 站 A/B rootfs 升级

 面向 Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘，同时记录实验板 CS 波形与实验记录表读回，测量时长不少于 30 min。处理 Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | 挂载失败告警 | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 CS 与验收评分表。

## 知识点 6：Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘边界与恢复

Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘在里，先量 3.3 V 供电、共地与实验板 CS 电平，避免反复复位掩盖根因。在中，Linux 路线第 6 站 A/B rootfs 升级的挂载失败告警往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 CS 复用、供电未起、实验记录表未使能 | 读回实验记录表与验收评分表，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| 挂载失败告警 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发事件计数、实验板 CS 波形与完成掉电测试 100 次返回值 | 修正配置、擦除对齐或超时 |
| 验收未通过 | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与挂载失败告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常挂载失败告警与验收未通过；修复前后写回复盘表。

## 知识点 7：从实验记录表看Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘

从实验记录表位域看，将 Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘归因于接口模式、块保护位与验收评分表使能位三项。Linux 路线第 6 站 A/B rootfs 升级的学习计划与复盘在里，从实验记录表与验收评分表的状态位入手，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次落在容差内。

- 平台事实：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口：Linux 路线第 6 站 A/B rootfs 升级须同时核对实验板 CS、实验记录表与验收评分表的读回条件。
- 公式展开：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 路线第 6 站 A/B rootfs 升级数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接

> 以下链接把中的 Linux 路线第 6 站 A/B rootfs 升级与学习计划与复盘放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [存储电路地回流与布局：存储故障根因与复位恢复（加密）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-001)（硬件开发 · HW-08）
- [磨损寿命模拟与建模：LittleFS 挂载/目录/原子写（掉电）](/docs/software/r07-sw07-storage-test-debug-perf/116-filesystem-04-04-littlefs-mount-atomic)（软件编程 · SW-07）
- [RP2040 Flash 读写 API：QSPI 内存映射与 XIP（排错）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-013)（芯片专栏 · CH-03）

---

**上一篇**：[Linux 路线项目 1 工业网关存储：存储概念与术语表（坏块）](./017-ota-09-02-storage-concepts-terms.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux 路线第 1 站 MTD 子系统：能力地图与面试（满盘）](./019-spi-flash-01-20-capability-interview.md)
