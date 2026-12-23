---
category: course
description: 存储路线第 2 站 EEPROM/FRAM的存储概念与术语表：面向 CR-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- course
- cr-04
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- platform/course
- new
title: 存储路线第 2 站 EEPROM/FRAM：存储概念与术语表（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 存储路线第 2 站 EEPROM/FRAM：存储概念与术语表（校验）

> 工程提醒：要求同时留存固件/SDK 版本、4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次设置与课程实验记录表 + 示波器/逻辑分析仪 + 开发板的测量证据。

 索引：storage-concepts-terms；存储概念与术语表；校验；存储路线第 2 站 EEPROM/FRAM；故障复盘表；实验记录表；完成掉电测试 100 次；填写验收复盘表；实验板 SCK；CS 下降沿触发；接线错误；a0ed4ccdb1e0；校验 6935a1ab19b058fc62925635；指纹 cf5159ee427278c794cc5dd0。0x6935a1ab19b058fc62925635 0xcf5159ee427278c794cc5dd0 0xa0ed4ccdb1e0 0x6935a1ab19b0a0ed4c。

## 知识点 1：存储路线第 2 站 EEPROM/FRAM：校验场景下的存储概念与术语表结论

存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表在里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。开始存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表之前，先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。

- 记录号：；对象：存储路线第 2 站 EEPROM/FRAM（CR-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验。
- 目标模式：校验；主参考：存储课程路线（实验与验收记录）。
- 核心判据：实验板 SCK 波形、故障复盘表读回与页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储路线第 2 站 EEPROM/FRAM（CR-04）：I2C 地址、页写、写周期 5 ms、WP、FRAM 10^14 次，配置存储 2 个实验 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 100000000000000 次，保留 25 年 |
| F3 寄存器/配置 | 故障复盘表与实验记录表；接口调用完成掉电测试 100 次 / 填写验收复盘表 |
| F4 引脚/通道 | 实验板 SCK；中断/事件 CS 下降沿触发 |
| F5 异常与边界 | 接线错误；挂载失败告警 |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | 存储课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、I；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：存储路线第 2 站 EEPROM/FRAM的存储概念与术语表

就存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表而言，依据存储课程路线（实验与验收记录） 手册核对位域与复位值，确认页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次落在容差内。从故障复盘表位域看，将存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表归因于接口模式、块保护位与实验记录表使能位三项。

- 平台事实：课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。
- 对象与接口：存储路线第 2 站 EEPROM/FRAM 须同时核对实验板 SCK、故障复盘表与实验记录表的读回条件。
- 公式展开：页写 64 B 需 1 个写周期 5 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- 的公式口径按 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 存储课程路线（实验与验收记录） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、故障复盘表 |
| 接口调用 | 创建第一个 Flash 读写实验、记录串口输出与波形、完成掉电测试 100 次、填写验收复盘表 |
| 引脚/通道 | 实验板 CS、实验板 SCK、实验板 MISO |
| 中断/事件 | 实验 tick 中断、CS 下降沿触发、掉电测试触发 |
| 错误/边界 | 接线错误、挂载失败告警、验收未通过 |
| 平台事实 | 课程 l1 实验：W25Q128 CS/SCK/MOSI/MISO 接 3.3 V，读 JEDEC ID 0xEF4018，逻辑分析仪验证 Mode 0 与 50 MHz。；课程 l6 实验：LittleFS 写 4 KB 日志，100 次掉电测试 0 损坏，记录元数据双块与挂载耗时 15 ms。|
| 关键数值 | 容量与页写 4 KB，页写 64 B，接口 I2C 100 kHz；写周期 5 ms；耐久与保留耐久 100000000000000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以存储路线第 2 站 EEPROM/FRAM 数据手册为准 |

- 的核对基线（存储课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 64 B，接口 I2C 100 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000000000 次，保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：逻辑分析仪/示波器下的存储路线第 2 站 EEPROM/FRAM

就存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表而言，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。为了让第二个人复现，每次调整只改一个变量，并保存调整前后实验板 SCK 波形、故障复盘表读回与日志。

- 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，100 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000000000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | 接线错误 | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- 的数值口径为 calculated，在 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板复核；超差时按故障树核对实验板 SCK 与实验记录表。

## 知识点 4：对照与取舍：存储路线第 2 站 EEPROM/FRAM的存储概念与术语表

若将存储路线第 2 站 EEPROM/FRAM 用于量产，提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。面向存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表，用同一组 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次用例做移植回归，记录替代料批次与供货周期。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 存储课程路线（实验与验收记录） + 完成掉电测试 100 次 + 实验板 SCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板验证页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | 故障复盘表、CS 下降沿触发与填写验收复盘表语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次回归完成掉电测试 100 次与接线错误。

- 兼容提醒：核对实验板 SCK 复用、故障复盘表/实验记录表位域与 CS 下降沿触发语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：存储路线第 2 站 EEPROM/FRAM的接线错误

 针对存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。就存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表而言，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | 实验板 SCK 复用、供电未起、故障复盘表未使能 | 读回故障复盘表与实验记录表，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| 接线错误 | 页边界/写保护/超时配置或介质错误 | 查 CS 下降沿触发事件计数、实验板 SCK 波形与完成掉电测试 100 次返回值 | 修正配置、擦除对齐或超时 |
| 挂载失败告警 | 空间不足/校验失败/负载过高 | 记录 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次与接线错误 / 挂载失败告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常接线错误与挂载失败告警；修复前后写回复盘表。

## 知识点 6：存储路线第 2 站 EEPROM/FRAM验收清单与归档

存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表在里，核对实验板 SCK 波形、故障复盘表读回与 CS 下降沿触发计数，量产前追加 72 h 压力测试。按的记录，存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认存储路线第 2 站 EEPROM/FRAM 型号/修订版、存储课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）与记录号已归档。
- [ ] 核对的实验板 SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回故障复盘表与实验记录表，确认完成掉电测试 100 次调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次与页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次。
- [ ] 完成校验边界测试：5.0 V 拉偏、满盘/断电与异常注入、挂载失败告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与存储/文件系统/OTA 教学资料；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向存储路线第 2 站 EEPROM/FRAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：存储路线第 2 站 EEPROM/FRAM的存储概念与术语表

 面向存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表，按 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次写入故障复盘表与实验记录表，将结果写入验收记录与归档。在中，存储路线第 2 站 EEPROM/FRAM 的存储概念与术语表，调用填写验收复盘表并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤：
1. 确认存储课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入故障复盘表、实验记录表，调用完成掉电测试 100 次并立即读回。
4. 以 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次条件触发读写/挂载/升级测试，保存实验板 SCK 波形或日志与填写验收复盘表输出，按记录页 64 B、写周期 5 ms、I2C 100 kHz、耐久 100000000000000 次。
5. 注入接线错误对应异常，确认 CS 下降沿触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 存储路线第 2 站 EEPROM/FRAM | 存储概念与术语表 | 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次（Python 3.11）
# 平台：存储课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板
import os
import tempfile
import time

CAP_KB = 4
PAGE_B = 64
BLOCK_B = 512
TIMEOUT_MS = 100

def storage_step():
    # reg=故障复盘表 reg2=实验记录表 pin=实验板 SCK irq=CS 下降沿触发；完成掉电测试 100 次 / 填写验收复盘表
    pages = CAP_KB * 1024 // PAGE_B
    # 失败分支：接线错误 / 挂载失败告警；条件 4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次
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
    atomic_write("r07-.json", b'{"cid":"","pages":%d}' % pages)
    print("", "pages", pages, "block", block, "pin", "实验板 SCK", "irq", "CS 下降沿触发")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：存储路线第 2 站 EEPROM/FRAM / 存储概念与术语表
# 期望：4 KB、页 64 B、5 ms、I2C 100 kHz、100000000000000 次；故障复盘表 读回与写入一致，实验板 SCK 波形/电平正常
# 若失败：先查 实验记录表 状态位、接线错误 与 挂载失败告警，再记录 4 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 100 kHz，耐久 100000000000000 次，保留 25 年
echo "case= batch=CR-04 topic=eeprom pin=实验板 SCK irq=CS 下降沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板"
```


> 现场：存储路线第 2 站 EEPROM/FRAM 的校验版本首次运行报接线错误；检查发现实验板 SCK 复用与默认配置冲突、故障复盘表写入顺序错误，按填写验收复盘表→完成掉电测试 100 次修正并复测。

## 交叉链接

> 以下链接把中的存储路线第 2 站 EEPROM/FRAM 与存储概念与术语表放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [存储 EMC 预测试：存储测试点与仪器探头（校验）](/docs/hardware/r07-hw09-storage-test-life/028-spi-flash-10-16-storage-testpoint-probe)（硬件开发 · HW-09）
- [QSPI Flash 驱动四线读写：二进制格式与序列化落盘（满盘）](/docs/software/r07-sw03-flash-driver-filesystem/115-spi-flash-12-02-binary-format-persist)（软件编程 · SW-03）
- [RK3568 SPI NOR 与 U-Boot：分区表与双 Bank 启动（加密）](/docs/chips/r07-ch07-linux-soc-storage/008-ota-01-06-partition-dualbank-map)（芯片专栏 · CH-07）

---

**上一篇**：[存储路线第 8 站产线烧录：项目里程碑与作品（冷启动）](./064-ota-08-14-storage-project-milestone.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[存储路线第 4 站 LittleFS：常见卡点与突破（加密）](./066-filesystem-04-16-storage-stuck-points.md)
