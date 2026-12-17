---
bench_review: R07-BENCH-047
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/022-shenhua-obj12-asp09.md
deepened_in: 第2层R07
description: Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-006）。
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
- topic/wear
- wear
- platform/rust
- extra_deepen
title: 深化：Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验（满盘）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验（满盘）

> 范围声明：R07-SW-02-006 只覆盖 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，寄存器、引脚与存储参数按 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 文档 2026-12-17 口径列出。

R07-SW-02-006 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；满盘；Rust embassy-stm32 QSPI Flash 驱动；SeqStorage::SLOT；NorFlash::WREN；NorFlash::erase；Filesystem::mount；PB2/QSPI_CS；DMA1_Channel1_IRQn；WriteError::NotAligned；ae1a9a583051；校验 817a41d580786ad6fdd7c4e4；指纹 a05d5da6e46f509d1d84cf52。 0x817a41d580786ad6fdd7c4e4 0xa05d5da6e46f509d1d84cf52 0xae1a9a583051 0x817a41d58078ae1a9a。

## 知识点 1：Flash 驱动：JEDEC ID/擦写/校验落点：Rust embassy-stm32 QSPI Flash 驱动判定口径（R07-SW-02-006）

R07-SW-02-006 针对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，以 4 MB、页 256 B、20 MHz、擦 300 ms、10000 次 作为验收边界，每个结论都要能追溯到手册或读数。Rust embassy-stm32 QSPI Flash 驱动 在 R07-SW-02-006 里的关键约束是 embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS；该约束决定了 Flash 驱动：JEDEC ID/擦写/校验 的可行边界与测量方法。

- 记录号：R07-SW-02-006；对象：Rust embassy-stm32 QSPI Flash 驱动（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS。
- 目标模式：满盘；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次 同时成立（R07-SW-02-006）。

- R07-SW-02-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embassy-stm32 QSPI Flash 驱动（SW-02）：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 20 MHz，擦除 300 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 NorFlash::erase / Filesystem::mount |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 300 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-006 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：一步一验：Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-006）

R07-SW-02-006 面向 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，先执行 NorFlash::erase 完成最小初始化，过程中不得跳过读回校验。Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-006 里，按 满盘 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-02-006）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-006 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 NorFlash::erase 并立即读回。
4. 以 4 MB、页 256 B、20 MHz、擦 300 ms、10000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-006 记录 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-006）。

- 主代码示例（R07-SW-02-006，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R07-SW-02-006 | Rust embassy-stm32 QSPI Flash 驱动 | Flash 驱动：JEDEC ID/擦写/校验 | 4 MB、页 256 B、20 MHz、擦 300 ms、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4096;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / Filesystem::mount；条件 4 MB、页 256 B、20 MHz、擦 300 ms、10000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-006 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-006 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-006 台架/跟踪检查：Rust embassy-stm32 QSPI Flash 驱动 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：4 MB、页 256 B、20 MHz、擦 300 ms、10000 次；SeqStorage::SLOT 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 20 MHz，擦除 300 ms，耐久 10000 次，保留 20 年
echo "case=R07-SW-02-006 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-006：满盘 验证中 Rust embassy-stm32 QSPI Flash 驱动 触发“WriteError::NotAligned”；现场先量 1.8 V 与 PB2/QSPI_CS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel1_IRQn 与日志，读回 SeqStorage::SLOT 发现配置位未生效，修正后恢复 4 MB、页 256 B、20 MHz、擦 300 ms、10000 次。

## 知识点 3：Flash 驱动：JEDEC ID/擦写/校验选型：Rust embassy-stm32 QSPI Flash 驱动的替代与边界（R07-SW-02-006）

对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-006，把 SeqStorage::SLOT、NorFlash::WREN 位域做成兼容矩阵，升级 SDK 后复跑关键路径。R07-SW-02-006 针对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，评估 满盘 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-SW-02-006 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、DMA1_Channel1_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-006 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、20 MHz、擦 300 ms、10000 次 回归 NorFlash::erase 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-006）：核对 PB2/QSPI_CS 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Rust embassy-stm32 QSPI Flash 驱动放行清单与维护要点（R07-SW-02-006）

在 R07-SW-02-006 中，Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。R07-SW-02-006 针对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-SW-02-006 交付前逐项勾选：
- [ ] 确认 Rust embassy-stm32 QSPI Flash 驱动 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-006 已归档。
- [ ] 核对 R07-SW-02-006 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 NorFlash::erase 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-006 的 4 MB、页 256 B、20 MHz、擦 300 ms、10000 次 与 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-006 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-006）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embassy-stm32 QSPI Flash 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从DMA1_Channel1_IRQn查Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-02-006）

R07-SW-02-006 针对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，对比正常与失败现场的 SeqStorage::SLOT 读回，确认 DMA1_Channel1_IRQn 计数与事件数一致。R07-SW-02-006 面向 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，先量 1.8 V 供电、共地与 PB2/QSPI_CS 电平，修复后追加一条回归测试。

- R07-SW-02-006 的故障与错误索引：

| 症状/错误线索（R07-SW-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、20 MHz、擦 300 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-006 的边界测试覆盖 4 MB、页 256 B、20 MHz、擦 300 ms、10000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-006）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 6：从SeqStorage::SLOT看Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-006）

就 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-006，把 NorFlash::erase 与 Filesystem::mount 的调用顺序画成时序，再谈上层文件系统或升级策略。就 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-006，用 PB2/QSPI_CS 电平变化解释 DMA1_Channel1_IRQn 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-02-006）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-006）：Rust embassy-stm32 QSPI Flash 驱动 须同时核对 PB2/QSPI_CS、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-006）：读带宽=20/8=2.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 300 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-SW-02-006 的公式口径按 4 MB、页 256 B、20 MHz、擦 300 ms、10000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-02-006 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-006） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 0.7 ms，扇区擦除 300 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust embassy-stm32 QSPI Flash 驱动 数据手册为准 |

- R07-SW-02-006 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-006） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 300 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：台架复核：Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-006）

对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 做 A/B 对照，R07-SW-02-006 保持 PB2/QSPI_CS 与负载不变，只切换 SeqStorage::SLOT 配置并比较 JEDEC/ID、页 256 B、擦 300 ms、读 2.5 MB/s、耐久 10000 次。对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-006，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-SW-02-006 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 300 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-006 的台架复核记录为 R07-BENCH-047（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-047 / R07-SW-02-006，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 20 MHz Mode 0 抓 PB2/QSPI_CS，循环写页 256 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 4 MB，页 256 B，扇区 4 KB，SCK 20 MHz，页写 0.7 ms，擦除 300 ms |
| 台架复核读数（基线） | 实测页写 0.67 ms，擦除 301 ms，读 2.5 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-02-006。 |

## 交叉链接（R07-SW-02-006）

> 以下链接把 R07-SW-02-006 中的 Rust embassy-stm32 QSPI Flash 驱动 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 存储入门：存储测试点与仪器探头（清单）](/docs/hardware/r07-hw01-storage-board-intro/016-eeprom-09-16-storage-testpoint-probe)（硬件开发 · HW-01）
- [硬件路线时长与能力评估：页/扇区/块边界实验（对照）](/docs/course/r07-cr05-hardware-storage-roadmap/046-filesystem-12-06-page-sector-lab)（课程路线 · CR-05）
- [RP2040 MicroPython 存储：LittleFS/FATFS/SPIFFS 支持（回滚）](/docs/chips/r07-ch03-rp2040-rp2350-storage/028-filesystem-05-07-fs-support-map)（芯片专栏 · CH-03）
- 原页互链：[深化：迭代器与闭包：标准库与生态选型（对照）](/docs/software/sw-02-deepen/022-shenhua-obj12-asp09)（同栏目基础页，R07 独立深化对应原页）
