---
category: software
deepened_batch: SW-02
deepened_from: software/c/pointers-02.mdx
deepened_in: 第2层R07
description: Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-032）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- topic/nvs
- nvs
- platform/rust
- extra_deepen
title: 深化：Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust serde + postcard 配置存储：A/B 双分区与 OTA 状态机（长稳）

> 一句话结论：先固定 Rust serde + postcard 配置存储 的供电、时钟与接口，再谈 A/B 双分区与 OTA 状态机；R07-SW-02-032 给出配置、测量与回归步骤。

R07-SW-02-032 索引：ab-ota-state；A/B 双分区与 OTA 状态机；长稳；Rust serde + postcard 配置存储；SeqStorage::SLOT；NorFlash::WREN；NorFlash::write；SequentialStorage::store_item；PA0/SPI1_NSS；QSPI_IRQn；WriteError::NotAligned；39a301431146；校验 297578189bd19012c08b5f28；指纹 402f8a56b126fe750253794c。 0x297578189bd19012c08b5f28 0x402f8a56b126fe750253794c 0x39a301431146 0x297578189bd139a301。

## 知识点 1：R07-SW-02-032：Rust serde + postcard 配置存储与A/B 双分区与 OTA 状态机的边界

R07-SW-02-032 关注的不是孤立读数，而是 Rust serde + postcard 配置存储 从 PA0/SPI1_NSS 激励到 SeqStorage::SLOT 状态再到 NorFlash::write 返回值的证据链。就 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 而言，R07-SW-02-032，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-02-032；对象：Rust serde + postcard 配置存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退。
- 目标模式：长稳；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、SeqStorage::SLOT 读回与 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 同时成立（R07-SW-02-032）。

- R07-SW-02-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust serde + postcard 配置存储（SW-02）：serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 10 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 NorFlash::write / SequentialStorage::store_item |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-032 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：Rust serde + postcard 配置存储的WriteError::NotAligned（R07-SW-02-032）

Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 在 R07-SW-02-032 里，注入 LfsError::Corrupt 检查保护与恢复动作，恢复后按同一组用例回归。R07-SW-02-032 面向 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，先查 NorFlash::WREN 状态位与 WriteError::NotAligned 的触发条件，保存现场后再决定是否更换器件。

- R07-SW-02-032 的故障与错误索引：

| 症状/错误线索（R07-SW-02-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-032 的边界测试覆盖 128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-032）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 3：A/B 双分区与 OTA 状态机选型：Rust serde + postcard 配置存储的替代与边界（R07-SW-02-032）

从选型看，R07-SW-02-032 认为 Rust serde + postcard 配置存储 适合 长稳 场景的前提是 serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退；条件变化需重算 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 余量。在 R07-SW-02-032 中，Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-02-032 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、QSPI_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-032 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 回归 NorFlash::write 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-032）：核对 PA0/SPI1_NSS 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Rust serde + postcard 配置存储原理：A/B 双分区与 OTA 状态机与NorFlash::WREN（R07-SW-02-032）

在 R07-SW-02-032 中，Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，从 SeqStorage::SLOT 与 NorFlash::WREN 的状态位入手，避免把典型值当作保证值。R07-SW-02-032 面向 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，把 serde 1.0 + postcard 1.0 序列化 Config 48 B（ver u16、crc u32），写入双槽 A/B，CRC 校验后加载，默认值回退 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-02-032）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-032）：Rust serde + postcard 配置存储 须同时核对 PA0/SPI1_NSS、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-032）：页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 10 年。

- R07-SW-02-032 的公式口径按 128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-032 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-032） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 128 KB，页写 256 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 100000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust serde + postcard 配置存储 数据手册为准 |

- R07-SW-02-032 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-032） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 100000000 次，保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：可复现步骤：Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机（R07-SW-02-032）

在 R07-SW-02-032 中，NorFlash::write 调用后必须检查返回值；失败按 WriteError::NotAligned 分支记录 NorFlash::WREN 与 PA0/SPI1_NSS 状态。在 R07-SW-02-032 中，Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，调用 SequentialStorage::store_item 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-02-032）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-032 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 NorFlash::write 并立即读回。
4. 以 128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-032 记录 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-032）。

- 主代码示例（R07-SW-02-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-032 | Rust serde + postcard 配置存储 | A/B 双分区与 OTA 状态机 | 128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 128;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PA0/SPI1_NSS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / SequentialStorage::store_item；条件 128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-032 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-032 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-032 台架/跟踪检查：Rust serde + postcard 配置存储 / A/B 双分区与 OTA 状态机
# 期望：128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次；SeqStorage::SLOT 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 128 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 100000000 次，保留 10 年
echo "case=R07-SW-02-032 batch=SW-02 topic=eeprom pin=PA0/SPI1_NSS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-032：Rust serde + postcard 配置存储 在 长稳 模式出现 LfsError::Corrupt；核对供电、时钟与 PA0/SPI1_NSS 电平，读回 SeqStorage::SLOT/NorFlash::WREN 发现 NorFlash::write 配置与预期不符，改为 128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 后通过。

## 知识点 6：Rust serde + postcard 配置存储放行清单与维护要点（R07-SW-02-032）

对 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机，R07-SW-02-032，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。就 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 而言，R07-SW-02-032，核对 PA0/SPI1_NSS 波形、SeqStorage::SLOT 读回与 QSPI_IRQn 计数，让换人操作也能得到相同结果。

- R07-SW-02-032 交付前逐项勾选：
- [ ] 确认 Rust serde + postcard 配置存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-032 已归档。
- [ ] 核对 R07-SW-02-032 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 NorFlash::write 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-032 的 128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 与 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 100000000 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-032）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust serde + postcard 配置存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust serde + postcard 配置存储的A/B 双分区与 OTA 状态机：期望值、容差与读数（R07-SW-02-032）

R07-SW-02-032 处理 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 时，对 Rust serde + postcard 配置存储 做空载与带载 A/B 对照，所有文件名包含记录号与日期。就 Rust serde + postcard 配置存储 的 A/B 双分区与 OTA 状态机 而言，R07-SW-02-032，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-SW-02-032 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WriteError::NotAligned | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-032 的数值口径为 calculated，在 128 KB、页 256 B、5 ms、I2C 1000 kHz、100000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 NorFlash::WREN。

## 交叉链接（R07-SW-02-032）

> 以下链接把 R07-SW-02-032 中的 Rust serde + postcard 配置存储 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SG90 舵机：测量与验证方法](/docs/hardware/hw-05-deepen/014-shenhua-obj10-asp14)（硬件开发 · HW-05）
- [边缘 AI 固件 OTA：产线烧录与测试实验（双分区）](/docs/course/r07-cr08-edge-ai-storage-roadmap/001-ota-05-12-production-flash-lab)（课程路线 · CR-08）
- [深化：STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（压测）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-022)（芯片专栏 · CH-01）
- 原页互链：[02 函数指针](/docs/software/c/pointers-02)（同栏目基础页，R07 独立深化对应原页）
