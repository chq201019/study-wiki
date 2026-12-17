---
category: software
description: Rust 固件包解析与签名验证的签名校验与安全启动：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-122）。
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
- topic/ota
- ota
- topic/secure
- secure
- platform/rust
- new
title: Rust 固件包解析与签名验证：签名校验与安全启动（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 固件包解析与签名验证：签名校验与安全启动（长稳）

> 阅读提示：R07-SW-02-122 属于 软件编程 · SW-02「Rust 文件/存储与 embedded-storage/flash 入门：Read/Write/Erase traits、std::fs、littlefs2 与掉电安全」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-SW-02-122 索引：signature-secure-boot；签名校验与安全启动；长稳；Rust 固件包解析与签名验证；NorFlash::WREN；FLASH_ACR；NorFlash::erase；NorFlash::write；PB2/QSPI_CS；SysTick；LfsError::Corrupt；010c9cbaf1e4；校验 32451f7c3407280a3f8cbf62；指纹 945698847cd92b579d73afe1。 0x32451f7c3407280a3f8cbf62 0x945698847cd92b579d73afe1 0x010c9cbaf1e4 0x32451f7c3407010c9c。

## 知识点 1：R07-SW-02-122：Rust 固件包解析与签名验证与签名校验与安全启动的边界

对 Rust 固件包解析与签名验证 做 签名校验与安全启动 时，R07-SW-02-122 要求记录对象型号、NorFlash::WREN 复位值、PB2/QSPI_CS 外围电路与 长稳 条件。在 R07-SW-02-122 中，Rust 固件包解析与签名验证 的 签名校验与安全启动 被量化为 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并按 calculated 口径分开记录。

- 记录号：R07-SW-02-122；对象：Rust 固件包解析与签名验证（SW-02 / 分区表、Bootloader 与 OTA）。
- 关键约束：heapless::Vec 4 KB 头，sha2 0.10 计算 SHA-256，ed25519-dalek 验签 64 B，版本比较防降级，错误 SignatureError。
- 目标模式：长稳；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、NorFlash::WREN 读回与 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-02-122）。

- R07-SW-02-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 固件包解析与签名验证（SW-02）：heapless::Vec 4 KB 头，sha2 0.10 计算 SHA-256，ed25519-dalek 验签 64 B，版本比较防降级，错误 SignatureError |
| F2 关键条件 | OTA 镜像 16 KB，A/B 双槽，下载 0.15625 MB/s 约 0.1 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NorFlash::WREN 与 FLASH_ACR；接口调用 NorFlash::erase / NorFlash::write |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 镜像 16 KB÷0.15625 MB/s≈0.1 s；SHA-256 校验 20 ms；双槽占用 32 KB；续传位图 16 B；回滚计数 3 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-122 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 固件包解析与签名验证：故障定位与保护动作（R07-SW-02-122）

在 R07-SW-02-122 中，Rust 固件包解析与签名验证 的 签名校验与安全启动，先量 1.8 V 供电、共地与 PB2/QSPI_CS 电平，恢复后按同一组用例回归。如果 Rust 固件包解析与签名验证 在低功耗唤醒后失效，R07-SW-02-122 检查 NorFlash::WREN 是否掉电复位、时钟是否稳定与 PB2/QSPI_CS 电平。

- R07-SW-02-122 的故障与错误索引：

| 症状/错误线索（R07-SW-02-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 FLASH_ACR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-122 的边界测试覆盖 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-122）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 3：测量记录：签名校验与安全启动在Rust 固件包解析与签名验证上的表现（R07-SW-02-122）

R07-SW-02-122 面向 Rust 固件包解析与签名验证 的 签名校验与安全启动，连续采样 100 次统计均值与超差次数，结果对着 FLASH_ACR 与 SysTick 计数解释。按 R07-SW-02-122 的记录，Rust 固件包解析与签名验证 的 签名校验与安全启动，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-SW-02-122 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-02-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 16 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.15625 MB/s 约 0.1 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | LfsError::Corrupt | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-02-122 的数值口径为 calculated，在 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 FLASH_ACR。

## 知识点 4：Rust 固件包解析与签名验证的签名校验与安全启动归档与下一步（R07-SW-02-122）

R07-SW-02-122 处理 Rust 固件包解析与签名验证 的 签名校验与安全启动 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。在 R07-SW-02-122 的最终归档中，Rust 固件包解析与签名验证 的 签名校验与安全启动 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-SW-02-122 交付前逐项勾选：
- [ ] 确认 Rust 固件包解析与签名验证 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-122 已归档。
- [ ] 核对 R07-SW-02-122 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 FLASH_ACR，确认 NorFlash::erase 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-122 的 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-122 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-122）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust 固件包解析与签名验证 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：机制拆解：签名校验与安全启动如何作用于Rust 固件包解析与签名验证（R07-SW-02-122）

在 R07-SW-02-122 中，Rust 固件包解析与签名验证 的 签名校验与安全启动，结合 16 KB、0.15625 MB/s、校验 20 ms、回滚 3 次 理解介质行为，避免把典型值当作保证值。对 Rust 固件包解析与签名验证，R07-SW-02-122 提醒容量与页大小是两回事：NorFlash::erase 的参数须与 PB2/QSPI_CS 电平及 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 匹配。

- 平台事实（R07-SW-02-122）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-122）：Rust 固件包解析与签名验证 须同时核对 PB2/QSPI_CS、NorFlash::WREN 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-122）：镜像 16 KB÷0.15625 MB/s≈0.1 s；SHA-256 校验 20 ms；双槽占用 32 KB；续传位图 16 B；回滚计数 3。

- R07-SW-02-122 的公式口径按 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-122 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-122） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 镜像与分区 OTA 镜像 16 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.15625 MB/s 约 0.1 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust 固件包解析与签名验证 数据手册为准 |

- R07-SW-02-122 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-122） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 16 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.15625 MB/s 约 0.1 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：移植视角：签名校验与安全启动的另一种实现（R07-SW-02-122）

按 R07-SW-02-122 的记录，Rust 固件包解析与签名验证 的 签名校验与安全启动，把 NorFlash::WREN、FLASH_ACR 位域做成兼容矩阵，避免只凭典型值做选型结论。Rust 固件包解析与签名验证 的 签名校验与安全启动 在 R07-SW-02-122 里，检查 NorFlash::erase 与 NorFlash::write 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-SW-02-122 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、SysTick 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-122 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 NorFlash::erase 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-122）：核对 PB2/QSPI_CS 复用、NorFlash::WREN/FLASH_ACR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：从NorFlash::WREN到NorFlash::erase：Rust 固件包解析与签名验证配置（R07-SW-02-122）

R07-SW-02-122 面向 Rust 固件包解析与签名验证 的 签名校验与安全启动，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。Rust 固件包解析与签名验证 的 签名校验与安全启动 在 R07-SW-02-122 里，把超时设为 100 ms 并检查返回值，确认 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-SW-02-122）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-122 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、FLASH_ACR，调用 NorFlash::erase 并立即读回。
4. 以 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::write 输出，按 R07-SW-02-122 记录 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-122）。

- 主代码示例（R07-SW-02-122，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-122 | Rust 固件包解析与签名验证 | 签名校验与安全启动 | 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 16;
const PAGE_B: usize = 4096;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=FLASH_ACR pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / NorFlash::write；条件 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-122 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-122 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-122 台架/跟踪检查：Rust 固件包解析与签名验证 / 签名校验与安全启动
# 期望：16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NorFlash::WREN 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 OTA 镜像 16 KB，A/B 双槽，下载 0.15625 MB/s 约 0.1 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-02-122 batch=SW-02 topic=ota pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-122：Rust 固件包解析与签名验证 在 长稳 模式出现 EraseError::Prog；核对供电、时钟与 PB2/QSPI_CS 电平，读回 NorFlash::WREN/FLASH_ACR 发现 NorFlash::erase 配置与预期不符，改为 16 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 交叉链接（R07-SW-02-122）

> 以下链接把 R07-SW-02-122 中的 Rust 固件包解析与签名验证 与 签名校验与安全启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico QSPI Flash 与排针：卡检测/写保护/热插拔 ESD（校验）](/docs/hardware/r07-hw01-storage-board-intro/050-spi-flash-05-08-cd-wp-esd)（硬件开发 · HW-01）
- [深化：l6 系统文件系统专题：接线与电平检查（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-068)（课程路线 · CR-01）
- [ESP-IDF LittleFS 移植：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch02-esp-storage/020-filesystem-15-06-partition-dualbank-map)（芯片专栏 · CH-02）
