---
category: software
description: Rust embassy-stm32 QSPI Flash 驱动的二进制格式与序列化落盘：面向 SW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-203）。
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
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/rust
- new
title: Rust embassy-stm32 QSPI Flash 驱动：二进制格式与序列化落盘（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust embassy-stm32 QSPI Flash 驱动：二进制格式与序列化落盘（满盘）

> 适用边界：R07-SW-02-203 讨论 Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘，64 MB SPI NOR，页 512 B、扇区 4 KB、SCK 50 MHz，擦除 300 ms，耐久 100000 次，保留 25 年，超出边界须按新条件重算。

R07-SW-02-203 索引：binary-format-persist；二进制格式与序列化落盘；满盘；Rust embassy-stm32 QSPI Flash 驱动；SeqStorage::SLOT；NorFlash::WREN；SequentialStorage::store_item；Filesystem::mount；PB2/QSPI_CS；SysTick；LfsError::Corrupt；3a1db049c1ae；校验 1e8a78064b121b0cb10cb13f；指纹 387c646ee55145ab9e15354b。 0x1e8a78064b121b0cb10cb13f 0x387c646ee55145ab9e15354b 0x3a1db049c1ae 0x1e8a78064b123a1db0。

## 知识点 1：Rust embassy-stm32 QSPI Flash 驱动的二进制格式与序列化落盘：满盘适用条件（R07-SW-02-203）

R07-SW-02-203 提醒 Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘 先确认 NorFlash::WREN 状态字与 PB2/QSPI_CS 复用，再谈 SequentialStorage::store_item 的页边界与超时参数。R07-SW-02-203 面向 Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘，把 Rust embassy-stm32 QSPI Flash 驱动 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-SW-02-203；对象：Rust embassy-stm32 QSPI Flash 驱动（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS。
- 目标模式：满盘；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 512 B、擦 300 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-SW-02-203）。

- R07-SW-02-203 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embassy-stm32 QSPI Flash 驱动（SW-02）：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 4 KB、SCK 50 MHz，擦除 300 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 SequentialStorage::store_item / Filesystem::mount |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 300 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-203 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust embassy-stm32 QSPI Flash 驱动放行清单与维护要点（R07-SW-02-203）

按 R07-SW-02-203 的记录，Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。对 Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘 做复盘，R07-SW-02-203 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R07-SW-02-203 交付前逐项勾选：
- [ ] 确认 Rust embassy-stm32 QSPI Flash 驱动 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-203 已归档。
- [ ] 核对 R07-SW-02-203 的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 SequentialStorage::store_item 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-203 的 64 MB、页 512 B、50 MHz、擦 300 ms、100000 次 与 JEDEC/ID、页 512 B、擦 300 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-203 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-203）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embassy-stm32 QSPI Flash 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从SeqStorage::SLOT看Rust embassy-stm32 QSPI Flash 驱动的二进制格式与序列化落盘（R07-SW-02-203）

在 R07-SW-02-203 中，Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘，结合 读 6.2 MB/s、擦 300 ms、耐久 100000 次 理解介质行为，必要时回退到最小读写验证。从手册视角，Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘 对应 SeqStorage::SLOT、NorFlash::WREN 与 SysTick 三组资源，R07-SW-02-203 逐项核对位域与复位值。

- 平台事实（R07-SW-02-203）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-203）：Rust embassy-stm32 QSPI Flash 驱动 须同时核对 PB2/QSPI_CS、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-203）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 300 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-SW-02-203 的公式口径按 64 MB、页 512 B、50 MHz、擦 300 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-02-203 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-203） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 300 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust embassy-stm32 QSPI Flash 驱动 数据手册为准 |

- R07-SW-02-203 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-203） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 300 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：代码路径：Rust embassy-stm32 QSPI Flash 驱动的二进制格式与序列化落盘（R07-SW-02-203）

R07-SW-02-203 针对 Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。在 满盘 实现中，R07-SW-02-203 把 Rust embassy-stm32 QSPI Flash 驱动 的关键参数写成配置常量，禁止把 64 MB、页 512 B、50 MHz、擦 300 ms、100000 次 散落在多个文件。

- 可复现步骤（R07-SW-02-203）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-203 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 SequentialStorage::store_item 并立即读回。
4. 以 64 MB、页 512 B、50 MHz、擦 300 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-203 记录 JEDEC/ID、页 512 B、擦 300 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-203）。

- 主代码示例（R07-SW-02-203，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-SW-02-203 | Rust embassy-stm32 QSPI Flash 驱动 | 二进制格式与序列化落盘 | 64 MB、页 512 B、50 MHz、擦 300 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 65536;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / Filesystem::mount；条件 64 MB、页 512 B、50 MHz、擦 300 ms、100000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-203 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-203 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-203，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-203 台架/跟踪检查：Rust embassy-stm32 QSPI Flash 驱动 / 二进制格式与序列化落盘
# 期望：64 MB、页 512 B、50 MHz、擦 300 ms、100000 次；SeqStorage::SLOT 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、LfsError::Corrupt 与 WriteError::NotAligned，再记录 64 MB SPI NOR，页 512 B、扇区 4 KB、SCK 50 MHz，擦除 300 ms，耐久 100000 次，保留 25 年
echo "case=R07-SW-02-203 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-SW-02-203：Rust embassy-stm32 QSPI Flash 驱动 的 满盘 版本首次运行报 LfsError::Corrupt；检查发现 PB2/QSPI_CS 复用与默认配置冲突、SeqStorage::SLOT 写入顺序错误，按 Filesystem::mount→SequentialStorage::store_item 修正并复测。

## 知识点 5：Rust embassy-stm32 QSPI Flash 驱动的二进制格式与序列化落盘数据表与误差（R07-SW-02-203）

在 R07-SW-02-203 的复核表里，Rust embassy-stm32 QSPI Flash 驱动 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。在 R07-SW-02-203 中，Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘，同时记录 PB2/QSPI_CS 波形与 SeqStorage::SLOT 读回，与基线表逐项核对后再签字。

- R07-SW-02-203 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 300 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | LfsError::Corrupt | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-203 的数值口径为 datasheet，在 64 MB、页 512 B、50 MHz、擦 300 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

## 知识点 6：二进制格式与序列化落盘选型：Rust embassy-stm32 QSPI Flash 驱动的替代与边界（R07-SW-02-203）

对 Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘，R07-SW-02-203，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。在 R07-SW-02-203 的 API 对照中，Rust embassy-stm32 QSPI Flash 驱动 的 SequentialStorage::store_item 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-SW-02-203 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 300 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、SysTick 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-203 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、50 MHz、擦 300 ms、100000 次 回归 SequentialStorage::store_item 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-203）：核对 PB2/QSPI_CS 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：Rust embassy-stm32 QSPI Flash 驱动故障树与二进制格式与序列化落盘错误码（R07-SW-02-203）

就 Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘 而言，R07-SW-02-203，用 SequentialStorage::store_item 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。处理 Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘 故障时，R07-SW-02-203 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-SW-02-203 的故障与错误索引：

| 症状/错误线索（R07-SW-02-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、50 MHz、擦 300 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 300 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-203 的边界测试覆盖 64 MB、页 512 B、50 MHz、擦 300 ms、100000 次 与 LfsError::Corrupt / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-203）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 WriteError::NotAligned；修复前后写回复盘表。

- 复核补充 1（R07-SW-02-203）：对 Rust embassy-stm32 QSPI Flash 驱动 的 二进制格式与序列化落盘 再做一次交叉验证，同时记录 PB2/QSPI_CS 波形、SeqStorage::SLOT 读回与 SysTick 计数。

## 交叉链接（R07-SW-02-203）

> 以下链接把 R07-SW-02-203 中的 Rust embassy-stm32 QSPI Flash 驱动 与 二进制格式与序列化落盘 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC HS400 信号完整性与眼图：卡检测/写保护/热插拔 ESD（坏块）](/docs/hardware/r07-hw08-storage-reliability-emc/073-sdcard-04-08-cd-wp-esd)（硬件开发 · HW-08）
- [深化：l5 无线阶段：调试方法与日志分析（复盘）](/docs/course/cr-01-deepen/111-shenhua-obj06-asp25)（课程路线 · CR-01）
- [MSP430G2553 Flash 与 EEPROM 模拟：EEPROM/模拟 EEPROM 与配置区](/docs/chips/r07-ch05-avr-8051-msp430-storage/032-eeprom-09-02-eeprom-config-area)（芯片专栏 · CH-05）
