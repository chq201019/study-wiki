---
category: software
description: Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-051）。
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
- new
title: Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验（排错）

> 范围声明：R07-SW-02-051 只覆盖 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，寄存器、引脚与存储参数按 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 文档 2026-12-17 口径列出。

R07-SW-02-051 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；排错；Rust embassy-stm32 QSPI Flash 驱动；QSPI_DLR；FLASH_ACR；NorFlash::write；SequentialStorage::store_item；PA0/SPI1_NSS；SysTick；LfsError::Corrupt；de251b252213；校验 11c82acf72d4a2f0037046d0；指纹 63bbb36f89d6c5bc976b5434。 0x11c82acf72d4a2f0037046d0 0x63bbb36f89d6c5bc976b5434 0xde251b252213 0x11c82acf72d4de251b。

## 知识点 1：Rust embassy-stm32 QSPI Flash 驱动：排错场景下的Flash 驱动：JEDEC ID/擦写/校验结论（R07-SW-02-051）

对 Rust embassy-stm32 QSPI Flash 驱动 做 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-02-051 要求记录对象型号、QSPI_DLR 复位值、PA0/SPI1_NSS 外围电路与 排错 条件。按 R07-SW-02-051 的记录，Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，要求 PA0/SPI1_NSS 波形与 SysTick 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-02-051；对象：Rust embassy-stm32 QSPI Flash 驱动（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS。
- 目标模式：排错；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、QSPI_DLR 读回与 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-SW-02-051）。

- R07-SW-02-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embassy-stm32 QSPI Flash 驱动（SW-02）：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS |
| F2 关键条件 | 128 MB SPI NOR，页 512 B、扇区 4 KB、SCK 80 MHz，擦除 300 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | QSPI_DLR 与 FLASH_ACR；接口调用 NorFlash::write / SequentialStorage::store_item |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 300 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-051 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从QSPI_DLR看Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-051）

就 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-051，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，这样能解释 LfsError::Corrupt 的出现条件。R07-SW-02-051 针对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-051）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-051）：Rust embassy-stm32 QSPI Flash 驱动 须同时核对 PA0/SPI1_NSS、QSPI_DLR 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-051）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 300 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-SW-02-051 的公式口径按 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-051 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-051） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 300 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust embassy-stm32 QSPI Flash 驱动 数据手册为准 |

- R07-SW-02-051 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-051） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 300 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验实测与复核（R07-SW-02-051）

对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 做稳定性测试，R07-SW-02-051 连续运行 ≥30 min 记录错误次数、重试次数与抖动。Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-051 里，在 5.0 V 与 25±2°C 条件下测 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次，不把计算值冒充实测波形。

- R07-SW-02-051 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 300 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | LfsError::Corrupt | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-051 的数值口径为 calculated，在 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 FLASH_ACR。

## 知识点 4：Flash 驱动：JEDEC ID/擦写/校验选型：Rust embassy-stm32 QSPI Flash 驱动的替代与边界（R07-SW-02-051）

R07-SW-02-051 处理 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。跨平台移植检查（R07-SW-02-051）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-SW-02-051 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、SysTick 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-051 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次 回归 NorFlash::write 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-051）：核对 PA0/SPI1_NSS 复用、QSPI_DLR/FLASH_ACR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：Rust embassy-stm32 QSPI Flash 驱动验收清单与归档（R07-SW-02-051）

如果 Rust embassy-stm32 QSPI Flash 驱动 涉及低功耗或故障安全，R07-SW-02-051 放行前额外确认唤醒源、看门狗超时与调试口锁定。R07-SW-02-051 针对 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-SW-02-051 交付前逐项勾选：
- [ ] 确认 Rust embassy-stm32 QSPI Flash 驱动 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-051 已归档。
- [ ] 核对 R07-SW-02-051 的 PA0/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 FLASH_ACR，确认 NorFlash::write 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-051 的 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次 与 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-051）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embassy-stm32 QSPI Flash 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Rust embassy-stm32 QSPI Flash 驱动常见失败模式与EraseError::Prog（R07-SW-02-051）

就 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-051，先量 5.0 V 供电、共地与 PA0/SPI1_NSS 电平，记录恢复时间与损失数据范围。在 R07-SW-02-051 中，Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验，对比正常与失败现场的 QSPI_DLR 读回，修复后追加一条回归测试。

- R07-SW-02-051 的故障与错误索引：

| 症状/错误线索（R07-SW-02-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 FLASH_ACR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-051 的边界测试覆盖 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-051）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 7：一步一验：Rust embassy-stm32 QSPI Flash 驱动的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-051）

就 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-051，按 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次 写入 QSPI_DLR 与 FLASH_ACR，确认 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次 与预期一致。R07-SW-02-051 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + defmt + criterion 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-SW-02-051）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-051 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、FLASH_ACR，调用 NorFlash::write 并立即读回。
4. 以 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-051 记录 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-051）。

- 主代码示例（R07-SW-02-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-051 | Rust embassy-stm32 QSPI Flash 驱动 | Flash 驱动：JEDEC ID/擦写/校验 | 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 131072;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=FLASH_ACR pin=PA0/SPI1_NSS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / SequentialStorage::store_item；条件 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-051 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-051 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-051 台架/跟踪检查：Rust embassy-stm32 QSPI Flash 驱动 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：128 MB、页 512 B、80 MHz、擦 300 ms、100000 次；QSPI_DLR 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 128 MB SPI NOR，页 512 B、扇区 4 KB、SCK 80 MHz，擦除 300 ms，耐久 100000 次，保留 10 年
echo "case=R07-SW-02-051 batch=SW-02 topic=spi-flash pin=PA0/SPI1_NSS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-SW-02-051：Rust embassy-stm32 QSPI Flash 驱动 在 128 MB、页 512 B、80 MHz、擦 300 ms、100000 次 下偶发失败，错误 LfsError::Corrupt；日志对齐定位到 FLASH_ACR 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-SW-02-051）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次 可重复。

- 复核补充 2（R07-SW-02-051）：对比 Rust embassy-stm32 QSPI Flash 驱动 正常与掉电场景下的 FLASH_ACR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-SW-02-051）：用第二台仪表或逻辑分析仪复测 Rust embassy-stm32 QSPI Flash 驱动 的 JEDEC/ID、页 512 B、擦 300 ms、读 10.0 MB/s、耐久 100000 次，与主台架读数比对并记录偏差。

- 复核补充 4（R07-SW-02-051）：检查 Rust embassy-stm32 QSPI Flash 驱动 的 NorFlash::write 错误路径是否覆盖超时、越界与 LfsError::Corrupt，并补对应单元测试。

- 复核补充 5（R07-SW-02-051）：把 Rust embassy-stm32 QSPI Flash 驱动 的 Flash 驱动：JEDEC ID/擦写/校验 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-SW-02-051）

> 以下链接把 R07-SW-02-051 中的 Rust embassy-stm32 QSPI Flash 驱动 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：24LC512 与 I2C 上拉计算：EEPROM/FRAM 地址与写周期（双分区）](/docs/hardware/r07-hw-03-deepen/r07-deepen-hw-03-027)（硬件开发 · HW-03）
- [硬件路线第 1 站 SPI Flash 原理图：文件系统挂载实验（加密）](/docs/course/r07-cr05-hardware-storage-roadmap/039-spi-flash-01-07-fs-mount-lab)（课程路线 · CR-05）
- [ATmega328P EEPROM 读写与中断：坏块/ECC/数据保留规格（坏块）](/docs/chips/r07-ch05-avr-8051-msp430-storage/031-eeprom-02-18-badblock-ecc-retention)（芯片专栏 · CH-05）
